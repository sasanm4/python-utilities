"""File hashing and duplicate reporting. Report-only: never deletes."""
import hashlib
import os
import sys
from collections import defaultdict
from pathlib import Path

def sha256_of(path, chunk=1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()

def find_duplicates(root):
    by_hash = defaultdict(list)
    for dirpath, _, names in os.walk(root):
        for name in names:
            p = Path(dirpath) / name
            try:
                by_hash[(p.stat().st_size, sha256_of(p))].append(str(p))
            except OSError as exc:
                print(f"Skipped {p}: {exc}", file=sys.stderr)
    return [paths for paths in by_hash.values() if len(paths) > 1]

def rename_preview(root, prefix):
    """Return (old, new) pairs without renaming anything."""
    pairs = []
    for i, p in enumerate(sorted(Path(root).iterdir()), 1):
        if p.is_file():
            pairs.append((p.name, f"{prefix}-{i:03d}{p.suffix.lower()}"))
    return pairs

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "hash":
        print(sha256_of(sys.argv[2]))
    elif len(sys.argv) == 3 and sys.argv[1] == "duplicates":
        groups = find_duplicates(sys.argv[2])
        for group in groups:
            print("Duplicate group:")
            print("\n".join("  " + p for p in group))
        print(f"{len(groups)} duplicate group(s); nothing was deleted.")
    else:
        print("Usage: python file_tools.py hash FILE | duplicates FOLDER")
