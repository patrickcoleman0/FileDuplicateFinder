from pathlib import Path
import hashlib

CHUNK_SIZE = 1024 * 1024

def _hash_file(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with path.open('rb') as fh:
        for chunk in iter(lambda: fh.read(CHUNK_SIZE), b""):
            h.update(chunk)
    return h.hexdigest()

def find_duplicates(root: str, algo: str = "sha256", include_hidden: bool = False):
    root_path = Path(root)
    if not root_path.exists():
        raise FileNotFoundError(f"Path not found: {root}")
    mapping = {}
    size_groups = {}
    for p in root_path.rglob('*'):
        if p.is_file():
            name = p.name
            if not include_hidden and (name.startswith('.') or any(part.startswith('.') for part in p.parts)):
                continue
            try:
                size_groups.setdefault(p.stat().st_size, []).append(p)
            except (PermissionError, OSError):
                continue
    for _, files in size_groups.items():
        if len(files) < 2:
            continue
        for p in files:
            try:
                digest = _hash_file(p, algo)
            except (PermissionError, OSError):
                continue
            mapping.setdefault(digest, []).append(str(p))
    return mapping
