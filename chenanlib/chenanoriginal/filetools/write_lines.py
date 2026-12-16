from collections.abc import Iterable
from pathlib import Path


def write_lines(path: str | Path, lines: Iterable[str], *,
                overwrite: bool = False, encoding: str = "utf-8") -> None:
    """Write one newline per item. Existing files require overwrite=True."""
    with Path(path).open("w" if overwrite else "x", encoding=encoding) as stream:
        for line in lines:
            stream.write(line + "\n")
