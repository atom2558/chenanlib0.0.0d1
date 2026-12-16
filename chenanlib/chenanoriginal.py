"""Markers for values that have not been supplied."""


class DynamicNone:
    """A falsy marker distinct from None. Compare markers with 'is'."""

    __slots__ = ()

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "DynamicNone()"


MISSING = DynamicNone()
