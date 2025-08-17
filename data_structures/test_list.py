"""
The module executes variety of tests helping to understand different operations
with the list objects
"""
import logging

import pytest

logger = logging.getLogger(__name__)


def test_list_slicing_first_n_items() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    first_n_items = list_obj[:2]
    logger.info("%s", first_n_items)


def test_list_slicing_last_n_items() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    last_n_items = list_obj[-2:]
    logger.info("%s", last_n_items)


def test_list_slicing_middle_n_items() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    middle_n_items = list_obj[1: -2]
    logger.info("%s", middle_n_items)


def test_list_reversed() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    reversed_list = list_obj[::-1]
    logger.info("%s", reversed_list)


def test_list_slicing_every_other_element() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    every_other_item = list_obj[::2]
    logger.info("%s", every_other_item)


def test_list_shallow_copy() -> None:
    list_obj: list = [1, 2, 3, 4, 5]
    copied_list_obj = list_obj[::]
    logger.info("%s", copied_list_obj)
    assert copied_list_obj == list_obj
    assert copied_list_obj is not list_obj


if __name__ == "__main__":
    pytest.main()
