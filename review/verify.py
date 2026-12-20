"""Verify the NoAnt review package offline with Python 3 and Git."""
import hashlib
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
review = root / "review"
base = (review / "Apache-2.0.txt").read_bytes()
target = (root / "LICENSE").read_bytes()
patch = review / "NoAnt-0.4.patch"

def check(ok, reason):
    if not ok:
        raise SystemExit("Failed: " + reason)

check(hashlib.sha256(base).hexdigest() ==
      "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
      "reference bytes")
for line in (root / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ", 1)
    path = (root / name).resolve()
    check(root in path.parents and path.is_file(), name)
    check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
check(base[base.index(b"   5. Submission"):base.index(b"   END OF TERMS")] ==
      target[target.index(b"   5. Submission"):target.index(b"   10. Exclusions")],
      "sections 5 through 9")
check(b"apache" not in target.lower(), "renaming")
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "LICENSE"
    path.write_bytes(base)
    for flags, expected in (([], target), (["--reverse"], base)):
        subprocess.run(["git", "apply", "--whitespace=error", *flags, str(patch)],
                       cwd=tmp, check=True)
        check(path.read_bytes() == expected, "patch round trip")
print("OK: reference, checksums, sections 5-9, renaming and both patch directions.")
