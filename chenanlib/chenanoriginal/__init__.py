"""General-purpose tools and markers for missing values."""

from . import IOtools, arraytools, filetools, mathtools, stringtools


class DynamicNone:
    """A falsy marker distinct from None. Compare markers with 'is'."""

    __slots__ = ()

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "DynamicNone()"


MISSING = DynamicNone()

__all__ = [
    "IOtools", "arraytools", "filetools", "mathtools", "stringtools",
    "DynamicNone", "MISSING",
]
