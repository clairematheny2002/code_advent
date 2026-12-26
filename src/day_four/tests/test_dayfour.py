from day_four.src.main import find_all_permeations
from pathlib import Path
from collections import Counter

def test_find_all_permeations():
    expected = [
        "rgrr",
        "rgro",
        "rgry",
        "rgrg",
        "rgrb",
        "rgrv",
        "rgor",
        "rgoo",
        "rgoy",
        "rgog",
        "rgob",
        "rgov",
        "rgyr",
        "rgyo",
        "rgyy",
        "rgyg",
        "rgyb",
        "rgyv",
        "rggr",
        "rggo",
        "rggy",
        "rggg",
        "rggb",
        "rggv",
        "rgbr",
        "rgbo",
        "rgby",
        "rgbg",
        "rgbb",
        "rgbv",
        "rgvr",
        "rgvo",
        "rgvy",
        "rgvg",
        "rgvb",
        "rgvv"
    ]

    actual =  find_all_permeations("rg??")
    print(actual)
    assert len(actual) == 36
    assert actual == expected