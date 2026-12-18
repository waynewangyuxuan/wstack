"""Run from the wstack root. Break only a temporary copy of the store."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    test = Path(".wayne/verify/scripts/test_parallel.py")
    (root / test.parent).mkdir(parents=True)
    shutil.copy(test, root / test)
    shutil.copytree("skills", root / "skills")
    store = root / "skills/wayne-store/scripts/wayne_store.py"
    source = store.read_text()
    for replacement, expect in [
        ('"--exclude=results.txt", "--exclude=local/"', 'notes/results.txt'),
        ('"--exclude=other/"', 'local/app.zip'),
        ('"--exclude=local/"', None),
    ]:
        store.write_text(source.replace('"--exclude=local/"', replacement))
        result = subprocess.run([sys.executable, "-B", test, "Worktrees.test_recover_closed_bet_in_fresh_clones"],
                                cwd=root, text=True, capture_output=True)
        print(replacement, "exit", result.returncode)
        if expect:
            assert result.returncode == 1 and expect in result.stderr, result.stderr
        else:
            assert result.returncode == 0, result.stderr
