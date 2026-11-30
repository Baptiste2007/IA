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


   

    




    

    

                                