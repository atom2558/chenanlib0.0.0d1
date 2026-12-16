# Chenanlib

Chenanlib filters integer iterables, finds a maximum in one pass, and
distinguishes a missing value from an explicit `None`. It uses only the
Python standard library at runtime.

**Development version** · `0.0.0.dev1` (repository shorthand `0.0.0d1`)

## Get started

Use Python 3.10 or newer. From the repository root, run the examples
directly or install an editable copy in your virtual environment.

```sh
python -m pip install -e .
```

## Work with numbers

```pycon
>>> from chenanlib import find_odd, find_even, find_max_ife
>>> numbers = [-3, 0, 4, -3, 8]
>>> find_odd(numbers)
[-3, -3]
>>> find_even(numbers)
[0, 4, 8]
>>> find_max_ife(n for n in numbers if n < 0)
-3

```

Both filters build new lists and preserve order and duplicates. Empty
inputs return empty lists. Each function consumes an iterator once, so
create a fresh iterator for each call if you want to reuse the same data.

`find_max_ife` starts with the first item and compares each remaining
item against the current maximum. It uses constant extra space and raises
`ValueError` if the input is empty.

## Tell missing values apart from None

```pycon
>>> from chenanlib import MISSING
>>> settings = {"theme": None}
>>> settings.get("theme", MISSING) is None
True
>>> settings.get("language", MISSING) is MISSING
True

```

Each `DynamicNone()` creates a distinct falsy marker. Use the shared
`MISSING` marker and check identity with `is` so that valid values such
as `0`, `False`, and `None` remain distinguishable.

## Package guide

| Package | Exports |
| --- | --- |
| [arraytools.originaledit](chenanlib/arraytools/originaledit/) | `find_odd`, `find_even` |
| [arraytools.ifeedit](chenanlib/arraytools/ifeedit/) | `find_max_ife` |
| [chenanoriginal](chenanlib/chenanoriginal/) | `DynamicNone`, `MISSING` |
| [IOtools](chenanlib/IOtools/) | Reserved for input and output utilities |
| [mathtools](chenanlib/mathtools/) | Reserved for math utilities |
| [filetools](chenanlib/filetools/) | Reserved for file utilities |
| [stringtools](chenanlib/stringtools/) | Reserved for string utilities |

Each feature lives in its own package directory. Import names are case-sensitive.

```pycon
>>> from chenanlib.arraytools.ifeedit import find_max_ife
>>> find_max_ife([3, 7, 2])
7

```

This first draft reconstructs the API from earlier project notes. The
filter return values and marker behavior are provisional.

## Run the tests

```sh
python -m unittest discover -s tests -v
python -m doctest README.md
```
