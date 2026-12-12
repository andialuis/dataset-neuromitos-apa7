"""Ejemplo reproducible: resumen cuantitativo por categoría y tabla Markdown para tesis."""
import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "mitos_21.json"), encoding="utf-8") as f:
    data = json.load(f)

conteo = collections.Counter(m["categoria"] for m in data["mitos"])
print("Distribución de los 21 bulos educativos por categoría:\n")
for cat, n in conteo.most_common():
    etiqueta = "núcleo" if n == 1 else "núcleos"
    print(f"- {cat}: {n} {etiqueta}")
