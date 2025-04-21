from pathlib import Path
import hashlib

def _hash_file(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with path.open('rb') as fh:
        for chunk in iter(lambda: fh.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def find_duplicates(root: str, algo: str = "sha256", include_hidden: bool = False):
    root_path = Path(root)
    mapping = {}
    for p in root_path.rglob('*'):
        if p.is_file():
            name = p.name
            if not include_hidden and (name.startswith('.') or any(part.startswith('.') for part in p.parts)):
                continue
            try:
                digest = _hash_file(p, algo)
            except (PermissionError, OSError):
                continue
            mapping.setdefault(digest, []).append(str(p))
    return mapping
