"""Landsat teaching exercise, invented inputs. Author: Adrian Dunkley."""
from math import isfinite, isclose

# A pair means red, near-infrared reflectance. None means excluded by quality.
GRID = {"A": ((.13, .35), (.20, .30)), "B": ((.10, .40), (.12, .38)),
        "C": ((.12, .48), None), "D": (None, (.18, .30))}


def convert_dn(value):
    """For valid Landsat Collection 2 Level-2 surface reflectance only."""
    if type(value) is not int or not 7273 <= value <= 43636:
        raise ValueError("Expected an in-range integer after masking")
    return value * 0.0000275 - 0.2


def ndvi(pair):
    if pair is None:
        return None
    red, nir = pair
    if not all(isfinite(n) for n in pair) or red + nir == 0:
        return None
    return (nir - red) / (nir + red)


def inspect_grid(grid, threshold):
    if not isfinite(threshold) or not 0 <= threshold <= 2:
        raise ValueError("Use a drop between 0 and 2")
    valid, candidates = [], []
    for cell, (old, new) in grid.items():
        a, b = ndvi(old), ndvi(new)
        if a is None or b is None:
            continue
        valid.append(cell)
        if a - b >= threshold or isclose(a - b, threshold, abs_tol=1e-12, rel_tol=0):
            candidates.append(cell)
    return {"valid": valid, "candidate": candidates,
            "candidate_ha": len(candidates) * 0.09,
            "unknown_ha": (len(grid) - len(valid)) * 0.09}


if __name__ == "__main__":
    red, nir = convert_dn(12000), convert_dn(20000)
    print("Index A", ndvi((red, nir)))
    for limit in (.05, .20, .30):
        print(limit, inspect_grid(GRID, limit))
    assert inspect_grid(GRID, .20)["candidate"] == ["A"]
    assert ndvi((0, 0)) is None
    assert inspect_grid(GRID, .08)["candidate"] == ["A", "B"]
    try:
        convert_dn(0)
    except ValueError:
        pass
    else:
        raise AssertionError("Fill value was accepted")
