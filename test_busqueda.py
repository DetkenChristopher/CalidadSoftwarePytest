import pytest
from busqueda import busqueda_binaria_iterativo, busqueda_binario_recursiva, busqueda_lineal


test_cases = [
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 7, 6),   
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, 0),   
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10, 9),  
    ([1, 2, 3, 4, 5], 42, -1),                 
    ([], 5, -1),                               
]

@pytest.mark.parametrize("arr,objetivo,expected", test_cases)
def test_busqueda_lineal(arr, objetivo, expected):
    result = busqueda_lineal(arr.copy(), objetivo)
    assert (result if result is not None else -1) == expected

@pytest.mark.parametrize("arr,objetivo,expected", test_cases)
def test_busqueda_binaria_iterativo(arr, objetivo, expected):
    assert busqueda_binaria_iterativo(arr.copy(), objetivo) == expected

@pytest.mark.parametrize("arr,objetivo,expected", test_cases)
def test_busqueda_binario_recursiva(arr, objetivo, expected):
    assert busqueda_binario_recursiva(arr.copy(), objetivo) == expected