"""H3 (ver HIPOTESIS.md): ¿las instancias «no» cuestan más que las «sí»?

No corre nada nuevo: separa por respuesta las mediciones de resultados/experimento.csv y escribe
resultados/h3.csv (por tamaño, camino y respuesta: cantidad, tiempo mediano y nodos disponibles).
scipy no reporta nodos cuando el estado es 2 (infactible), así que para las «no» solo hay tiempo.

Uso:
    python analizar_h3.py
"""
import csv
import statistics

filas = list(csv.DictReader(open("resultados/experimento.csv")))
salida = []
for n in sorted({int(r["n"]) for r in filas}):
    for camino in ("directo", "via_A"):
        for estado in ("si", "no", "indeterminado"):
            g = [r for r in filas if int(r["n"]) == n and r["camino"] == camino and r["estado"] == estado]
            if g:
                nodos = [int(r["nodos"]) for r in g if r["nodos"] not in ("", "None")]
                salida.append(dict(n=n, camino=camino, respuesta=estado, cantidad=len(g),
                                   tiempo_mediana=round(statistics.median(float(r["tiempo"]) for r in g), 4),
                                   nodos_media=round(statistics.mean(nodos), 1) if nodos else ""))

with open("resultados/h3.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(salida[0]))
    w.writeheader()
    w.writerows(salida)

print("  n   camino  respuesta  cant  mediana(s)  nodos")
for r in salida:
    print(f"{r['n']:4d} {r['camino']:>8} {r['respuesta']:>13} {r['cantidad']:3d} {r['tiempo_mediana']:10.3f}  {r['nodos_media']}")
print("\nCociente mediana «no» / mediana «sí» cuando hay de las dos:")
for camino in ("directo", "via_A"):
    for n in sorted({r["n"] for r in salida}):
        t = {r["respuesta"]: r["tiempo_mediana"] for r in salida if r["n"] == n and r["camino"] == camino}
        if "si" in t and "no" in t:
            print(f"  {camino:>8} n = {n:3d}: {t['no'] / t['si']:7.1f}×")
