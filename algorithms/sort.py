"""
Bubble sort: We iterate through element of array, starting from each taken element 
we go to the very end of the array, comparing neighbour pair of elements 
and moving the bigger one to the right, so in the end of each iteration 
we acquire the biggest element of the unsorted part of the array and move it 
to the end of the unsorted part 
Time complexity O(n²) 
Space complexity O(1) 
Stable 
Almost never used in practice

Insertion sort: We iterate through elements of the array, for each element 
we check all the previous values and if there are any bigger than current element, 
we shift them one element to the right and then put the current value in the slot 
which got empty after shifting 
Time complexity O(N²) 
Space complexity: O(1) 
Stable 
Useful in online sorting and for small data 

Selection sort: We iterate through "slots" of the array, and for every slot 
we are checking all the next values, find there the least one and 
swap the values of the element in current slot with the element with the least value 
Time complexity: O(N²) 
Space complexity: O(1)
Not stable 
Useful, if the amount of writing operations must be minimized and for small data 

Quick sort: We recusively split the original array to 2 parts, 
following the next rules: 
- we select a pivot value (either first element or last or median or random) and 
estimate its proper position in the array 
- we partially sort the current array in the way, so all the elements on the left 
from the estimated position are smaller than pivot value, and on the right - bigger 
We execute recursive operation until the recursive function is called with 
the pointer left lower than pointer right 
Time complexity O(n*log n) - worst case O(n²)
Space complexity O(1), but also stack usage O(log n)
Not stable

Merge sort
We recursively split the array into 2 equal parts until we get arrays of length 1
And then we go back, sorting the array by merging the sub-arrays in proper sequence
Time complexity: O(n*log n) - worst case is the same
Space complexty: O(n) + stack O(log n)
Stable

Tim sort
Combination of merge and insertion sorts:
- define min run (32)
- divide the array by sectors of min run length and execute insertion sort for each sector
- merge sectors
Time complexity: O(n*log n) - in the worst case as well
Space complexity: O(n)
Stable

Heap sort

Radix sort

Shell sort
"""

from typing import List


def bubble_sort(array: List[int]) -> List[int]:
    """Bubble sort
    """
    n = len(array)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array


def insertion_sort(array: List[int]) -> List[int]:
    """Insertion sort
    """
    n = len(array)
    for i in range(1, n):
        el = array[i]
        j = i - 1
        while j >= 0 and array[j] > el:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = el
    return array


def selection_sort(array: List[int]) -> List[int]:
    """Selection sort
    """
    n = len(array)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if array[j] < array[idx_min]:
                idx_min = j
        array[i], array[idx_min] = array[idx_min], array[i]
    return array


def quick_sort_out_of_place(array: List[int]) -> List[int]:
    """Quick sort
    """
    if len(array) <= 1:
        return array
    pivot = array[len(array) // 2]
    left = [el for el in array if el < pivot]
    middle = [el for el in array if el == pivot]
    right = [el for el in array if el > pivot]
    return quick_sort_out_of_place(left) + middle + quick_sort_out_of_place(right)


def quick_sort_in_place(array: List[int], left: int = 0, right: int = None) -> List[int]:
    """Quick sort
    """
    if right is None:
        right = len(array) - 1

    def partion(array, left, right):
        pivot = array[right]
        i = left
        for j in range(left, right):
            if array[j] <= pivot:
                array[i], array[j] = array[j], array[i]
                i += 1
        array[i], array[right] = array[right], array[i]
        return i

    if left < right:
        pi = partion(array, left, right)
        quick_sort_in_place(array, left, pi - 1)
        quick_sort_in_place(array, pi + 1, right)
    return array


def merge_sort(array: List[int]):
    """Merge sort
    """
    aux = [None] * len(array)

    def merge(left, middle, right):
        nonlocal array
        nonlocal aux
        l_idx, r_idx, k = left, middle, left
        while l_idx < middle and r_idx < right:
            if array[l_idx] <= array[r_idx]:
                aux[k] = array[l_idx]
                l_idx += 1
            else:
                aux[k] = array[r_idx]
                r_idx += 1
            k += 1
        while l_idx < middle:
            aux[k] = array[l_idx]
            l_idx += 1
            k += 1
        while r_idx < right:
            aux[k] = array[r_idx]
            r_idx += 1
            k += 1
        array[left:right] = aux[left:right]

    def sort(left, right):
        if right - left > 1:
            middle = (left + right) // 2
            sort(left, middle)
            sort(middle, right)
            merge(left, middle, right)

    sort(0, len(array))
    return array
