# Hipótesis del experimento (3.2)

> Escrita y con commit **antes** de correr `python experimento.py`: la fecha del commit
> demuestra que la hipótesis es previa a las mediciones.
> Redactada por Claude Code a pedido de los integrantes (ver la declaración de uso de IA del informe).

**¿Cuál de los dos caminos será más rápido: por Independent Set o 3-SAT directo?**

El camino directo será más rápido en todos los tamaños, y la diferencia crecerá con n.

**¿Por qué?**

1. *Tamaño.* El programa directo tiene n variables y m restricciones. El de Independent Set tiene
   3m variables (un vértice por literal) y |E| + 1 restricciones: 3m aristas de los triángulos más
   una por cada par x_i / ¬x_i en cláusulas distintas. Con m = round(4.26 n), contando sin resolver
   nada, para n = 100 son 100 variables y 426 restricciones contra 1278 variables y 5365
   restricciones: unas 13 veces más variables y 12 veces más restricciones. Cada nodo de branch and
   bound resuelve un programa lineal más grande.
2. *Relajación.* En los dos caminos la relajación lineal es inútil como cota: con todo en ½, cada
   cláusula da 3/2 ≥ 1 en el directo, y en Independent Set cada arista da ½ + ½ = 1 ≤ 1 y la suma da
   3m/2 ≥ m. Las dos relajaciones son factibles siempre, también en las fórmulas insatisfacibles, así
   que ninguna poda por cota y los dos dependen de ramificar. La relajación no favorece a ninguno.
3. *Espacio de búsqueda.* El directo ramifica sobre las n variables de la fórmula (2^n
   asignaciones). Independent Set ramifica sobre 3m vértices y tiene muchas soluciones equivalentes:
   una misma asignación corresponde a muchos independientes, según qué literal verdadero se elija en
   cada cláusula. Esa simetría hace que branch and bound explore más nodos para probar un «no».
   El presolve de HiGHS podría detectar los triángulos como cliques y achicar la diferencia, pero no
   esperamos que la elimine.

**¿Hasta qué tamaño n esperan que llegue cada uno dentro de 60 s?**

Las fórmulas están en el umbral m ≈ 4.26 n, donde 3-SAT aleatorio es más difícil y la mitad de las
instancias son «no», que obligan a recorrer todo el árbol. Esperamos que el directo resuelva todas
las instancias hasta n ≈ 80 y empiece a fallar por tiempo en n = 100–150, y que el camino por
Independent Set resuelva todas hasta n ≈ 40 y empiece a fallar en n = 60–80.
