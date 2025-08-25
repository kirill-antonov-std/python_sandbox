""" test_sort
"""
from sort import (
    bubble_sort,
    insertion_sort,
    selection_sort,
    quick_sort_out_of_place,
    quick_sort_in_place,
    merge_sort)
import pytest

unsorted_array = [4, 8, 1, 4, 8, 12, 27, 1, 46, 3, 1, 6, 9, 10]


def test_bubble_sort():
    """ test_bubble_sort
    """
    sorted_array = bubble_sort(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


def test_insertion_sort():
    """ test_insertion_sort
    """
    sorted_array = insertion_sort(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


def test_selection_sort():
    """ test_selection_sort
    """
    sorted_array = selection_sort(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


def test_quick_sort_out_of_place():
    """ test_quick_sort_out_of_place
    """
    sorted_array = quick_sort_out_of_place(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


def test_quick_sort_in_place():
    """ test_quick_sort_in_place
    """
    sorted_array = quick_sort_in_place(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


def test_merge_sort():
    """ test_merge_sort
    """
    sorted_array = merge_sort(unsorted_array[:])
    assert sorted_array == sorted(unsorted_array)


if __name__ == "__main__":
    pytest.main(["algorithms/tests/test_sort.py"])
