from pathlib import Path


def list_files(folder: str | Path, pattern: str = "*") -> list[Path]:
    """Return sorted file paths matching a glob pattern."""
    return sorted(path for path in Path(folder).glob(pattern) if path.is_file())
