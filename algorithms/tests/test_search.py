""" test_sort
"""
from search import (
    linear_search,
    binary_search
)
import pytest

unsorted_array = [4, 8, 1, 4, 8, 12, 27, 1, 46, 3, 1, 6, 9, 10]


def test_linear_search():
    """ test_linear_search
    """
    target = 46
    idx = linear_search(unsorted_array, target=target)
    assert idx == unsorted_array.index(target)


def test_linear_search_missing():
    """ test_linear_search_missing
    """
    target = 13
    idx = linear_search(unsorted_array, target=target)
    assert idx == -1


def test_binary_search():
    """ test_binary_search
    """
    target = 46
    sorted_array = sorted(unsorted_array)
    idx = binary_search(sorted_array, target=target)
    assert idx == sorted_array.index(target)


def test_binary_search_missing():
    """ test_binary_search_missing
    """
    target = 13
    sorted_array = sorted(unsorted_array)
    idx = binary_search(sorted_array, target=target)
    assert idx == -1


if __name__ == "__main__":
    pytest.main(["algorithms/tests/test_search.py"])
