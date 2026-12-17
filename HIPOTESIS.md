# Hipótesis del experimento (3.2)

**¿Cuál de los dos caminos será más rápido: por Independent Set o 3-SAT directo?**

Creemos que el camino directo va a ser mucho más rápido, en todos los tamaños.

**¿Por qué?**

La cantidad de interruptores (variables 0/1) en el grafo crece un montón, por la cantidad de vértices
que hay. Con n = 200 son más de 2300 interruptores más que en el directo. La cantidad de reglas
igualmente crece un montón, por todas las aristas que hay que poner para no incluir los opuestos.

En el directo las ramas avanzan parejo: si ya sabemos el valor de una variable, sea 1 o 0, únicamente
nos toca decidir las otras.

En el grafo, cuando se elige un vértice, ya se satisface todo ese triángulo y se ponen en 0 los
opuestos. Pero cuando no se elige, todavía quedan un montón de opciones, porque lo único que dice es
que no se eligió ese vértice para esa cláusula. Como esa rama deja tanto por decidir, creemos que el
grafo abre más nodos.

**¿Hasta qué tamaño n esperan que llegue cada uno dentro de 60 s?**

El grafo se pasa antes de los 60 s y el directo llega a un n mayor, por varios tamaños de la lista
20, 40, 60, 80, 100, 150, 200. Contamos que un camino llega a un tamaño si resuelve al menos 3 de las
5 fórmulas.
