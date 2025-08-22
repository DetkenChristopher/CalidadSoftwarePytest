import time


arr=[1,5,5,3,0]

def obtener_primer_elemento(arr):
    #print(arr[0])  # Imprime el primer elemento del arreglo
    #print(arr[1])
    return arr[0]

def busquedaLineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
   
   
   
   
#complejidad constramte
print(obtener_primer_elemento(arr))

# 0 complejifaf lineal
print(busquedaLineal(arr,0))