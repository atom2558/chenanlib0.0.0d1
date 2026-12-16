from pathlib import Path


def read_lines(path: str | Path, encoding: str = "utf-8") -> list[str]:
    """Read lines without line endings, keeping blank lines."""
    return Path(path).read_text(encoding=encoding).splitlines()
