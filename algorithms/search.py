"""
Linear search: iterate through all the elements of array,
comparing value of each element with the target one
Time complexity: O(n)

Binary search: take a median element and compare it with the target.
If not equal than take the median element of the subbaray on the left/right and
repeat. Do so until the element is found
Time complexity: O(log n)
Works only for sorted arrays
"""

from typing import List


def linear_search(array: List[int], target: int) -> int:
    """Linear search
    """
    for idx, num in enumerate(array):
        if num == target:
            return idx
    return -1


def binary_search(array: List[int], target: int) -> int:
    """Binary search
    """
    left = 0
    right = len(array) - 1
    while left <= right:
        mid = (left + right) // 2
        if target > array[mid]:
            left = mid + 1
        elif target < array[mid]:
            right = mid - 1
        else:
            return mid
    return -1
