import pytest
from calculadora import sumar,restar,multiplicar,dividir


@pytest.mark.parametrize("a, b, esperando", [
    (2,3,5),
    (-2,2,0),
    (0,0,0)
])
def test_sumar(a, b, esperando):
    assert sumar(a,b)== esperando
    
def test_restar():
    assert restar(2,5)==-3
    assert restar(5,2)==3
    assert restar(0,0)==0
    
def test_multiplicar():
    assert multiplicar(2,3)==6
    assert multiplicar(0,5)==0
    assert multiplicar(-1,5)==-5
 
    
def test_dividir():
    assert dividir(6,3)==2.0
    assert dividir(5,2)==2.5
    with  pytest.raises(ZeroDivisionError):
        dividir(5,0)
   
    