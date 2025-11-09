arr = [5,6,8,9,4,3,1]

# segundo for arr - el tamaño de mi arreglo voy resta i que es numero de elementos que ya tiene su posicion final
# j - seyala el primer elemento de mis parejas 
# if si el valor de la izquierda es mayor que el de la derecha, estos intercambiaran de posicion

for i in range(len(arr)):
    for j in range(len(arr)-i-1):
        if arr[j] > arr[j+1]:
            temp = arr[j]
            arr[j] = arr[j+1]
            arr[j+1] = temp
            
            print(arr)