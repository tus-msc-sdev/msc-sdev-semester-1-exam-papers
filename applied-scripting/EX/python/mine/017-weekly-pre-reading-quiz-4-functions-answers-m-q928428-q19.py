"""Q19: which assert is the correct PyTest test for calc_area()?"""

import pytest


def calc_area(length, width):
    return length * width


print("0.1 * 0.2 =", repr(0.1 * 0.2))
print()


def option_a():
    assert calc_area() == 0.02


def option_b():
    assert calc_area(0.1, 0.2) == 0.02


def option_c():
    length, width = 0.1, 0.2  # defined here only so we can see the real issue
    assert calc_area == length * width


def option_d():
    assert calc_area(0.1, 0.2) == pytest.approx(0.02, rel=1e-4)


for name, fn in [("a", option_a), ("b", option_b), ("c", option_c), ("d", option_d)]:
    try:
        fn()
        print(f"({name}) PASSES")
    except AssertionError:
        print(f"({name}) FAILS   - AssertionError")
    except Exception as err:
        print(f"({name}) FAILS   - {type(err).__name__}: {err}")
