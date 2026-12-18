import fcntl
import os
import re
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path


class RecordError(Exception):
    pass


def git(repo, *args, **env):
    return subprocess.run(["git", "-C", repo, *args], env={**os.environ, **env},
                          text=True, capture_output=True, check=True).stdout.rstrip("\n")


def origin(repo):
    if "origin" in git(repo, "remote").splitlines():
        url = git(repo, "remote", "get-url", "origin")
        return re.sub(r"^(https?://)[^/]*@", r"\1", url)
    return ""


def head(repo):
    return git(repo, "rev-parse", "--revs-only", "HEAD")


def checkouts(root):
    for entry in git(root, "worktree", "list", "--porcelain", "-z").split("\0\0"):
        if not entry:
            continue
        fields = dict(item.split(" ", 1) for item in entry.split("\0") if " " in item)
        path = Path(fields["worktree"])
        if (path / ".git").exists():
            yield path, fields.get("branch", "").removeprefix("refs/heads/")


def tracks_records(root):
    modes = {bool(git(path, "ls-files", "--", ".wayne")) for path, _ in checkouts(root)}
    if len(modes) != 1:
        raise RecordError("linked worktrees disagree on tracking .wayne/. Align their branches before syncing.")
    return modes.pop()


def project_id(root, common):
    url = origin(root)
    if not url:
        return common.parent.name
    name = re.sub(r"^.*[:/]([^/]+)/([^/]+)$", r"\1-\2", url.rstrip("/").removesuffix(".git"))
    if name.lower() in ("", ".", "..", ".git") or "/" in name or name.startswith("-"):
        raise RecordError("cannot derive a safe project name from origin")
    return name


@contextmanager
def exclusive(directory):
    directory.mkdir(parents=True, exist_ok=True)
    fd = os.open(directory, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def copy_records(source, target):
    target.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rsync", "-ac", "--delete", "--exclude=.store-head", "--exclude=.DS_Store",
                    "--exclude=local/", str(source) + "/", str(target) + "/"], check=True)


def merge(store, revision, subject):
    try:
        git(store, "merge", "-q", "--no-edit", "--allow-unrelated-histories", "-m", subject, revision)
    except subprocess.CalledProcessError as error:
        if (store / ".git/MERGE_HEAD").exists():
            git(store, "merge", "--abort")
        raise RecordError(f"could not merge {revision} into {store}. Both versions kept.\n"
                          f"{error.stdout}{error.stderr}".strip()) from error


def snapshot(store, folder, base, subject):
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(GIT_INDEX_FILE=str(Path(tmp) / "index"), GIT_WORK_TREE=str(folder.parent))
        if base:
            git(store, "read-tree", base, **env)
        git(store, "add", "-A", "--", folder.name, **env)
        ignored = git(store, "ls-files", "--others", "--ignored", "--exclude-standard",
                      "--", folder.name, **env)
        if ignored:
            raise RecordError(f"private Git rules would omit these records. Move private data "
                              f"under local/ or fix the ignore rule before syncing.\n{ignored}")
        tree = git(store, "write-tree", **env)
        if base and tree == git(store, "rev-parse", base + "^{tree}"):
            return
        if not base and not git(store, "ls-tree", tree):
            return
        parents = ["-p", base] if base else []
        revision = git(store, "commit-tree", tree, *parents, "-m", subject)
        merge(store, revision, subject)


def sync(store, mine, name, subject):
    shared = store / name
    if shared.is_symlink() or mine.is_symlink():
        raise RecordError("expected real project directories")
    marker = mine / ".store-head"
    if mine.exists():
        base = marker.read_text().strip() if marker.is_file() else ""
        if base:
            if not re.fullmatch(r"[0-9a-f]{40,64}", base):
                raise RecordError(f"invalid revision in {marker}")
            git(store, "cat-file", "-e", base + "^{commit}")
        with tempfile.TemporaryDirectory() as tmp:
            staged = Path(tmp) / name
            copy_records(mine, staged)
            snapshot(store, staged, base, subject)
    restore(store, mine, shared)


def restore(store, mine, shared):
    if not mine.exists() and not shared.exists():
        return
    shared.mkdir(exist_ok=True)
    copy_records(shared, mine)
    revision = head(store)
    if revision:
        with tempfile.NamedTemporaryFile(mode="w", dir=mine, delete=False) as new:
            new.write(revision + "\n")
        os.replace(new.name, mine / ".store-head")


def update(message, change=None, on_saved=None):
    root = Path(git(".", "rev-parse", "--show-toplevel"))
    mine = root / ".wayne"
    if tracks_records(root):
        if change:
            result = change(mine)
            if on_saved:
                on_saved(result)
            return result
        print("store: this repo commits .wayne itself; nothing to mirror")
        return

    common = Path(git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    store = Path(os.environ.get("WAYNE_STORE") or Path.home() / "wayne-store").resolve()
    name = project_id(root, common)
    with exclusive(store):
        exclude = common / "info/exclude"
        exclude.parent.mkdir(exist_ok=True)
        if not exclude.exists() or ".wayne/" not in exclude.read_text().splitlines():
            with exclude.open("a") as out:
                out.write("\n.wayne/\n")
        if not (store / ".git").exists():
            git(store, "init", "-q", "-b", "main")
        if (store / ".git/MERGE_HEAD").exists() or git(store, "status", "--porcelain"):
            raise RecordError(f"inspect unsaved changes in {store} before syncing")
        remote = origin(store)
        if remote:
            branch = git(store, "branch", "--show-current")
            git(store, "fetch", "-q", "origin")
            if git(store, "branch", "-r", "--list", f"origin/{branch}"):
                merge(store, f"origin/{branch}", "Sync the private store")
        subject = f"{name}: {message}"
        sync(store, mine, name, subject)
        if change:
            with tempfile.TemporaryDirectory() as tmp:
                staged = Path(tmp) / name
                staged.mkdir()
                if (store / name).exists():
                    copy_records(store / name, staged)
                result = change(staged)
                snapshot(store, staged, head(store), subject)
            if on_saved:
                on_saved(result)
            restore(store, mine, store / name)
        if remote and head(store):
            try:
                git(store, "push", "-q", "origin", "HEAD")
            except subprocess.CalledProcessError as error:
                raise RecordError(f"{message} saved locally. Private push failed. "
                                  f"Retry scripts/store.\n{error.stderr}") from error
        if change:
            return result
        print(f"store: synced {name}")


def run(command):
    name = Path(sys.argv[0]).name
    try:
        command()
    except subprocess.CalledProcessError as error:
        sys.exit(f"{name}: {error.stderr or error.stdout or error}")
    except (OSError, RecordError) as error:
        sys.exit(f"{name}: {error}")
