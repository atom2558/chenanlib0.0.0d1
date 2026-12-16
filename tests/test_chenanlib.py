import unittest

from chenanlib import MISSING, DynamicNone, find_even, find_max_ife, find_odd


class ArrayTests(unittest.TestCase):
    def test_order_and_duplicates(self):
        data = [-3, 0, 4, -3, -2, 1]
        self.assertEqual(find_odd(data), [-3, -3, 1])
        self.assertEqual(find_even(data), [0, 4, -2])
        self.assertEqual(data, [-3, 0, 4, -3, -2, 1])

    def test_empty_filters(self):
        self.assertEqual(find_even([]), [])
        self.assertEqual(find_odd([]), [])

    def test_generators(self):
        self.assertEqual(find_even(iter(range(5))), [0, 2, 4])
        self.assertEqual(find_odd(iter(range(5))), [1, 3])

    def test_negative_maximum(self):
        self.assertEqual(find_max_ife(iter([-5, -2, -9])), -2)

    def test_single_item(self):
        self.assertEqual(find_max_ife([0]), 0)

    def test_empty_maximum(self):
        with self.assertRaises(ValueError):
            find_max_ife([])


class MarkerTests(unittest.TestCase):
    def test_missing_and_explicit_none(self):
        self.assertIs({}.get("key", MISSING), MISSING)
        self.assertIsNone({"key": None}.get("key", MISSING))

    def test_marker_identity(self):
        self.assertFalse(MISSING)
        self.assertIsNot(DynamicNone(), MISSING)
        self.assertEqual(repr(MISSING), "DynamicNone()")


class PackageTests(unittest.TestCase):
    def test_package_directories(self):
        from importlib import import_module

        for name in (
            "arraytools.originaledit", "arraytools.ifeedit", "chenanoriginal",
            "IOtools", "mathtools", "filetools", "stringtools",
        ):
            with self.subTest(name=name):
                package = import_module(f"chenanlib.{name}")
                self.assertTrue(hasattr(package, "__path__"))

    def test_public_imports(self):
        from chenanlib.arraytools import ifeedit, originaledit
        from chenanlib.chenanoriginal import DynamicNone as Marker

        self.assertIs(ifeedit.find_max_ife, find_max_ife)
        self.assertIs(originaledit.find_even, find_even)
        self.assertIs(originaledit.find_odd, find_odd)
        self.assertIs(Marker, DynamicNone)
