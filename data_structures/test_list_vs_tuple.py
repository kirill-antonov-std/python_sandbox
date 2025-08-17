"""
The module executes variety of tests helping to understand difference between
built-in Python data types: list and tuple
"""
from datetime import datetime
import logging

from pympler.asizeof import asizeof
import pytest


logger = logging.getLogger(__name__)


def test_mutability_modify_object() -> None:
    """ Tests mutability of list and tuple data calsses
    """
    # arrange
    list_obj: list = [1, 2, 3, 4, 5]
    logger.info("List object has been created (%i) with values %s",
                id(list_obj), list_obj)
    tuple_obj: tuple = (1, 2, 3, 4, 5)
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - change contained object
    list_obj[2] = 6
    with pytest.raises(Exception) as exc_info:
        # pylint: disable-next=unsupported-assignment-operation
        tuple_obj[2] = 6

    # assert
    assert list_obj == [1, 2, 6, 4, 5]
    logger.info("The second element of the list object has been modified %s",
                list_obj)
    assert tuple_obj == (1, 2, 3, 4, 5)
    logger.info("The second element of the tuple object has not been modified %s",
                tuple_obj)
    assert exc_info is not None
    logger.info("An exception %s has been raised with the text: %s",
                exc_info.typename, exc_info.value)


def test_mutability_append_object() -> None:
    # arrange
    list_obj: list = [1, 2, 3, 4, 5]
    logger.info("List object has been created (%i) with values %s",
                id(list_obj), list_obj)
    tuple_obj: tuple = (1, 2, 3, 4, 5)
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - append another object
    list_obj.append(6)
    with pytest.raises(Exception) as exc_info:
        # pylint: disable-next=no-member
        tuple_obj.append(6)

    # assert
    assert list_obj == [1, 2, 3, 4, 5, 6]
    logger.info("List object has been created (%i) with values %s",
                id(list_obj), list_obj)
    assert tuple_obj == (1, 2, 3, 4, 5)
    logger.info(
        f"An element has not been added to the tuple object {tuple_obj}")
    assert exc_info is not None
    logger.info(
        f"An exception {exc_info.typename} has been raised with the text: {exc_info.value}")


def test_hasability() -> None:
    # arrange
    list_obj: list = [1, 2, 3, 4, 5]
    logger.info("List object has been created (%i) with values %s",
                id(list_obj), list_obj)
    tuple_obj: tuple = (1, 2, 3, 4, 5)
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - remove an object
    list_obj.remove(3)
    with pytest.raises(Exception) as exc_info:
        # pylint: disable-next=no-member
        tuple_obj.remove(3)

    # assert
    assert list_obj == [1, 2, 4, 5]
    logger.info(f"An element has been removed from the list object {list_obj}")
    assert tuple_obj == (1, 2, 3, 4, 5)
    logger.info(
        f"An element has not been removed from the tuple object {tuple_obj}")
    assert exc_info is not None
    logger.info(
        f"An exception {exc_info.typename} has been raised with the text: {exc_info.value}")


def test_memory_empty() -> None:
    # arrange
    list_obj: list = []
    logger.info("List object has been created (%i) with values %s",
                id(list_obj), list_obj)
    tuple_obj: tuple = ()
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - retrieve memory usage
    list_obj_size = asizeof(list_obj)
    tuple_obj_size = asizeof(tuple_obj)
    diff = list_obj_size - tuple_obj_size

    # assert
    assert list_obj_size is not None
    logger.info(f"The size of the empty list object is {list_obj_size} bytes")
    assert tuple_obj_size is not None
    logger.info(
        f"The size of the empty tuple object is {tuple_obj_size} bytes")
    assert diff > 0
    logger.info(
        f"Size of the empty list is bigger than size of the empty tuple by {diff} bytes")


def test_memory_one_integer() -> None:
    # arrange
    list_obj: list = [1]
    logger.info(
        "List object has been created (%i) with values %s", id(list_obj), list_obj)
    tuple_obj: tuple = (1, )
    logger.info(type(tuple_obj))
    logger.info(len(tuple_obj))

    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - retrieve memory usage
    list_obj_size = asizeof(list_obj)
    tuple_obj_size = asizeof(tuple_obj)
    diff = list_obj_size - tuple_obj_size

    # assert
    assert list_obj_size is not None
    logger.info(
        f"The size of the list object with one integer is {list_obj_size} bytes")
    assert tuple_obj_size is not None
    logger.info(
        f"The size of the tuple object with one integer is {tuple_obj_size} bytes")
    assert diff > 0
    logger.info(
        f"Size of the list is bigger than size of the tuple by {diff} bytes")


def test_memory_ten_integers() -> None:
    # arrange
    list_obj: list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    logger.info(
        "List object has been created (%i) with values %s", id(list_obj), list_obj)
    tuple_obj: tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - retrieve memory usage
    list_obj_size = asizeof(list_obj)
    tuple_obj_size = asizeof(tuple_obj)
    diff = list_obj_size - tuple_obj_size

    # assert
    assert list_obj_size is not None
    logger.info(
        f"The size of the list object with ten integers is {list_obj_size} bytes")
    assert tuple_obj_size is not None
    logger.info(
        f"The size of the tuple object with ten integers is {tuple_obj_size} bytes")
    assert diff > 0
    logger.info(
        f"Size of the list is bigger than size of the tuple by {diff} bytes")


def test_memory_hundred_integers() -> None:
    # arrange
    list_obj: list = list(range(1, 101, 1))
    logger.info(
        "List object has been created (%i) with values %s", id(list_obj), list_obj)
    tuple_obj: tuple = tuple(range(1, 101, 1))
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)

    # act - retrieve memory usage
    list_obj_size = asizeof(list_obj)
    tuple_obj_size = asizeof(tuple_obj)
    diff = list_obj_size - tuple_obj_size

    # assert
    assert list_obj_size is not None
    logger.info(
        f"The size of the list object with hundred integers is {list_obj_size} bytes")
    assert tuple_obj_size is not None
    logger.info(
        f"The size of the tuple object with hundred integers is {tuple_obj_size} bytes")
    assert diff > 0
    logger.info(
        f"Size of the list is bigger than size of the tuple by {diff} bytes")


def test_timings_iteration() -> None:
    # arrange
    LENGTH = 10000000
    list_obj: list = list(range(1, LENGTH + 1, 1))
    logger.info(
        f"List object has been created ({id(list_obj)}) with {LENGTH} elements")
    tuple_obj: tuple = tuple(range(1, LENGTH + 1, 1))
    logger.info(
        f"Tuple object has been created ({id(tuple_obj)}) with {LENGTH} elements")

    # act - remove an object
    list_timing = datetime.now()
    for _ in list_obj:
        continue
    list_timing = (datetime.now() - list_timing).total_seconds()
    tuple_timing = datetime.now()
    for _ in tuple_obj:
        continue
    tuple_timing = (datetime.now() - tuple_timing).total_seconds()
    diff = list_timing - tuple_timing

    # assert
    assert list_timing is not None
    logger.info(
        f"Iteration over list of {LENGTH} elemnts took {list_timing} seconds")
    assert tuple_timing is not None
    logger.info(
        f"Iteration over tuple of {LENGTH} elemnts took {tuple_timing} seconds")
    assert diff > 0
    logger.info(f"Iteration over list is {diff * 1000} miliseconds longer")


def test_timings_random_index() -> None:
    # arrange
    LENGTH = 10000000
    list_obj: list = list(range(1, LENGTH + 1, 1))
    logger.info(
        f"List object has been created ({id(list_obj)}) with {LENGTH} elements")
    tuple_obj: tuple = tuple(range(1, LENGTH + 1, 1))
    logger.info(
        f"Tuple object has been created ({id(tuple_obj)}) with {LENGTH} elements")

    # act - remove an object
    index = 593021
    list_timing = datetime.now()
    _ = list_obj[index]
    list_timing = (datetime.now() - list_timing).total_seconds()
    tuple_timing = datetime.now()
    _ = tuple_obj[index]
    tuple_timing = (datetime.now() - tuple_timing).total_seconds()
    diff = list_timing - tuple_timing

    # assert
    assert list_timing is not None
    logger.info(
        f"Random index access in the list of {LENGTH} elemnts took {list_timing} seconds")
    assert tuple_timing is not None
    logger.info(
        f"Random index access in the tuple of {LENGTH} elemnts took {tuple_timing} seconds")
    assert diff > 0
    logger.info(
        f"Random index access in list is {diff * 1000} miliseconds longer")


def test_timings_literals() -> None:
    # act - remove an object
    list_timing = datetime.now()
    list_obj = [1, 2, 3, 4, 5]
    list_timing = (datetime.now() - list_timing).total_seconds()
    logger.info(
        "List object has been created (%i) with values %s", id(list_obj), list_obj)
    tuple_timing = datetime.now()
    tuple_obj = (1, 2, 3, 4, 5)
    tuple_timing = (datetime.now() - tuple_timing).total_seconds()
    logger.info("Tuple object has been created (%i) with values %s",
                id(tuple_obj), tuple_obj)
    diff = list_timing - tuple_timing

    # assert
    assert list_timing is not None
    logger.info(f"Creation of the list literal took {list_timing} seconds")
    assert tuple_timing is not None
    logger.info(f"Creation of the tuple literal took {tuple_timing} seconds")
    assert diff > 0
    logger.info(
        f"Creation of a list literal is {diff * 1000} miliseconds longer")


if __name__ == "__main__":
    pytest.main()
