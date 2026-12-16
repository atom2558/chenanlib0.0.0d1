"""Convenience functions for everyday Python programs."""

from . import chenanoriginal, int_float_edition
from .chenanoriginal import DynamicNone, MISSING
from .chenanoriginal.arraytools import find_even, find_odd
from .int_float_edition import find_max as find_max_ife

__version__ = "0.0.0.dev1"
__all__ = [
    "chenanoriginal", "int_float_edition", "DynamicNone", "MISSING",
    "find_even", "find_odd", "find_max_ife",
]
