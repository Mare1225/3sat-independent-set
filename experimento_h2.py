"""H2 (ver HIPOTESIS.md): ¿cambia la dificultad con la proporción m/n?

Con n fijo, para cada proporción m/n se generan `--por-ratio` fórmulas (semilla fija) y se miden los
dos caminos igual que en experimento.py. Escribe resultados/h2.csv, resultados/h2_resumen.csv y
figuras/h2_*.png; no toca los resultados del experimento principal.

Uso:
    python experimento_h2.py            # n = 60; m/n ∈ {3, 3.5, 4, 4.26, 4.5, 5, 6}; 5 por proporción; 60 s
    python experimento_h2.py --rapido   # prueba de humo: n = 15, 2 por proporción, límite 5 s
"""
import argparse
import csv
import statistics
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from experimento import correr


def resumir(filas):
    resumen = []
    for (ratio, camino) in sorted({(r["ratio"], r["camino"]) for r in filas}):
        g = [r for r in filas if r["ratio"] == ratio and r["camino"] == camino]
        resumen.append(dict(ratio=ratio, m=g[0]["m"], camino=camino,
                            tiempo_mediana=statistics.median(r["tiempo"] for r in g),
                            nodos_media=statistics.mean([r["nodos"] for r in g if r["nodos"] is not None] or [float("nan")]),
                            resueltas=sum(r["estado"] != "indeterminado" for r in g) / len(g),
                            si=sum(r["estado"] == "si" for r in g), no=sum(r["estado"] == "no" for r in g)))
    return resumen


def graficar(resumen, n, limite):
    Path("figuras").mkdir(exist_ok=True)
    for clave, etiqueta, log in [("tiempo_mediana", "tiempo (s, mediana)", True),
                                 ("resueltas", f"fracción resuelta en {limite:g} s", False)]:
        fig, ax = plt.subplots(figsize=(5, 3.2))
        for camino, nombre in [("via_A", "por Independent Set"), ("directo", "3-SAT directo")]:
            pts = [(r["ratio"], r[clave]) for r in resumen if r["camino"] == camino]
            ax.plot(*zip(*pts), marker="o", label=nombre)
        ax.axvline(4.267, color="gray", linestyle=":", linewidth=1)
        if log:
            ax.set_yscale("log")
        ax.set_xlabel(f"m/n (cláusulas por variable), n = {n}")
        ax.set_ylabel(etiqueta)
        ax.legend()
        fig.tight_layout()
        fig.savefig(f"figuras/h2_{clave}.png", dpi=200)
        plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=60)
    p.add_argument("--ratios", type=float, nargs="+", default=[3, 3.5, 4, 4.26, 4.5, 5, 6])
    p.add_argument("--por-ratio", type=int, default=5)
    p.add_argument("--limite", type=float, default=60)
    p.add_argument("--semilla", type=int, default=2026)
    p.add_argument("--rapido", action="store_true")
    a = p.parse_args()
    if a.rapido:
        a.n, a.por_ratio, a.limite = 15, 2, 5
    filas = []
    for ratio in a.ratios:
        print(f"--- m/n = {ratio}", flush=True)
        filas += [dict(ratio=ratio, **r) for r in correr([a.n], a.por_ratio, ratio, a.limite, a.semilla)]
    resumen = resumir(filas)
    Path("resultados").mkdir(exist_ok=True)
    sufijo = "_rapido" if a.rapido else ""
    for nombre, datos in [(f"h2{sufijo}.csv", filas), (f"h2_resumen{sufijo}.csv", resumen)]:
        with open(f"resultados/{nombre}", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(datos[0]))
            w.writeheader()
            w.writerows(datos)
    print("\n m/n     m  camino   mediana(s)  nodos  resueltas  sí/no")
    for r in resumen:
        print(f"{r['ratio']:5.2f} {r['m']:4d} {r['camino']:>8} {r['tiempo_mediana']:11.3f} {r['nodos_media']:6.0f}"
              f" {r['resueltas']:9.0%}  {r['si']}/{r['no']}")
    if not a.rapido:
        graficar(resumen, a.n, a.limite)
        print("Gráficas en figuras/h2_*.png")
