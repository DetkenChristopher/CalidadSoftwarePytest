

def busqueda_lineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i]== objetivo:
            return i
        
def busqueda_binaria_iterativo(arr, objetivo):
    izq= 0
    der= len(arr)-1
    while izq<= der:
        print(arr[izq:der+1])
        medio=(izq+der)//2
        if arr[medio]==objetivo:
            return medio
        elif arr[medio]<objetivo:
            izq=medio+1
        else:
            der=medio-1
    return -1

def busqueda_binario_recursiva(arr, objetivo, izq=0, der=None):
    if not der:der=len(arr)-1
    if izq>der:return -1
    medio=(izq+der)//2
    if arr[medio]==objetivo:
        return medio
    elif arr[medio] < objetivo:
        return busqueda_binario_recursiva(arr, objetivo, medio + 1, der)
    else:
        return busqueda_binario_recursiva(arr, objetivo, izq, medio-1)    
    








arr=[1,2,3,4,5,6,7,8,9,10]
#print(busqueda_lineal(arr,8))
#print(busqueda_binaria_iterativo(arr,7))
print(busqueda_binario_recursiva(arr, 7))