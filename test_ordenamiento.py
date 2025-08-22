import pytest
from ordenamiento import bibble_short,insertion_sort,merge_short,quick_sort,seleccion_short
test_cases = [
    ([8, 4, 3, 1, 8, 9, 4, 5], [1, 3, 4, 4, 5, 8, 8, 9]),
    ([], []),
    ([1], [1]),
    ([5, 2], [2, 5]),
    ([3, 3, 3], [3, 3, 3]),
    ([10, -1, 2, -10, 5], [-10, -1, 2, 5, 10]),
]

@pytest.mark.parametrize("input_arr,expected", test_cases)
def test_bibble_short(input_arr, expected):
    assert bibble_short(input_arr.copy()) == expected

@pytest.mark.parametrize("input_arr,expected", test_cases)
def test_seleccion_short(input_arr, expected):
    assert seleccion_short(input_arr.copy()) == expected

@pytest.mark.parametrize("input_arr,expected", test_cases)
def test_insertion_sort(input_arr, expected):
    assert insertion_sort(input_arr.copy()) == expected

@pytest.mark.parametrize("input_arr,expected", test_cases)
def test_merge_short(input_arr, expected):
    arr_copy = input_arr.copy()
    merge_short(arr_copy)
    assert arr_copy == expected

@pytest.mark.parametrize("input_arr,expected", test_cases)
def test_quick_sort(input_arr, expected):
    assert quick_sort(input_arr.copy()) == expected