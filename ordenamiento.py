

def bibble_short(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1]= arr[j+1], arr[j]
    return arr


def seleccion_short(arr):
    n=len(arr)
    print(arr)
    for i in range(n):
        min_idx=i
        for j in range(i+1 ,n):
            if arr[j]<arr[min_idx]:
                min_idx=j
        arr[i], arr[min_idx]= arr[min_idx] ,arr[i]
        print(arr)
    return arr

def insertion_sort(arr):
    n=len(arr)
    print (arr)
    for i in range(1, n):
        key=arr[i]
        j=i-1
        print(f"key:{key},i:{i}, j:{j}, arr:{arr}")
        while j>=0 and key< arr[j]:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key
    return arr

def merge_short(arr):
    print(arr)
    if len(arr)>1:
        mitad=len(arr)//2
        arr_izquierda=arr[:mitad]
        arr_derecha=arr[mitad:]
        
        merge_short(arr_izquierda)
        merge_short(arr_derecha)
        
        i=j=k=0
        
        while i < len(arr_izquierda) and j < len(arr_derecha):
            if arr_izquierda[i]< arr_derecha[j]:
                arr[k]=arr_izquierda[i]
                i+=1
            else:
                arr[k]=arr_derecha[j]
                j+=1
            k+=1
        while i < len(arr_izquierda):
            arr[k]=arr_izquierda[i]
            i+=1
            k+=1
        while j < len(arr_derecha):
            arr[k]=arr_derecha[i]
            j+=1
            k+=1
        return arr
    
def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[len(arr)//2]
    arr_izq=[i for i in arr if i< pivot]
    arr_der=[i for i in arr if i> pivot]
    arr_mitad=[i for i in arr if i== pivot]
    return quick_sort(arr_izq)+ arr_mitad+ quick_sort(arr_der)
    
    
    
    
arr=[8,4,3,1,8,9,4,5]
print(bibble_short(arr))
arr=[8,4,3,1,8,9,4,5]
print(seleccion_short(arr))
arr=[8,4,3,1,8,9,4,5]
print(insertion_sort(arr))
arr=[8,4,3,1,8,9,4,5]
print(merge_short(arr))
arr=[8,4,3,1,8,9,4,5]
print(quick_sort(arr))