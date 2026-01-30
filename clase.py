lista=[7,20,4,12,3,2,5,6,8,19]


#ordenamiento

for i in range(10):
    for j in range(10-1):
        if lista[j]>lista[j+1]:
            temp=lista[j]
            lista[j]=lista[j+1]
            lista[j+1]=temp
print(lista)


#busqueda
for i in range(10):
    if lista[i]==12:
        print("Numero encontrado de forma existosa",i)