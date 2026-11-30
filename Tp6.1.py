import random
import numpy as np
import time


def getVectorX(m):
   
    return np.random.rand(m)




def getListX(m):
    monTableau = []

    for i in range(m):
        monTableau.append(random.random())

    return monTableau


unNombre = 3
start = time.time()
print(f"vectorX: {getVectorX(unNombre)}")
end = time.time()
print(f"Temps écoulé du code avec tableau standard et boucle : {end - start:.4f}s")

start = time.time()
print(f"listX: {getListX(unNombre)}")
end = time.time()
print(f"Temps écoulé du code avec tableau standard et boucle : {end - start:.4f}s")

#--------------------------------------------------------------------------------------------------------------

#Exercice 2 :

w1, w2, b = 0.3, -0.7, 1.2
# en list :
x1 = getVectorX(unNombre)

x2 = getVectorX(unNombre)
  
start = time.time()
for i in range(unNombre):
    z = w1 * x1[i] + w2 * x2[i] + b 

print("z =",z)
end = time.time()    
print(f"Temps écoulé du code  : {end - start:.4f}s")
#----------------------------------------------------------------------------------------------------------------

# en vector : 
start = time.time()
   
x1 = getListX(unNombre)
x2 = getListX(unNombre)

z_vec = w1 * x1 + w2 * x2 + b 
print("z_vec =",z_vec)
end = time.time()    
print(f"Temps écoulé du code  : {end - start:.4f}s")
                                