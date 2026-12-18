"""Count the distinct file targets in the 0009 draft captured at c500c3b."""
import posixpath
import re
import subprocess

revision = "c500c3b"
base = ".wayne/bets/0009-wstack-eval"
draft = subprocess.check_output(["git", "show", f"{revision}:{base}/summary.md"], text=True)
tree = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", revision], text=True)
targets = {
    posixpath.normpath(base + "/" + link.partition("#")[0])
    for link in re.findall(r"\]\(([^)]+)\)", draft)
    if not link.startswith(("#", "/", "https:", "http:"))
}
missing = targets.difference(tree.splitlines())
print(f"{len(targets)} targets, {len(targets) - len(missing)} present, {len(missing)} missing")
for path in sorted(missing):
    print(path)
