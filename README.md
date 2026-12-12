# Dataset Abierto: 21 Bulos Educativos y Referencias Verificadas (APA 7 / BibTeX)

[![DOIs Verificados](https://img.shields.io/badge/32_DOIs-Verificados-059669.svg)](referencias.bib)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-059669.svg)](LICENSE)

Base de datos abierta y validada del **Apéndice I** de [*Didáctica con Viveza Criolla*](https://andialuis.com/libro), pensada para **tesistas de posgrado (UAGRM / UCB)**, formadores e investigadores en pedagogía y ciencia cognitiva.

## Contenido y estándares incluidos (v1.1)

- **`mitos_21.csv` y `mitos_21.json`:** Los 21 núcleos completos enriquecidos con `categoria` pedagógica y `claves_bib` vinculadas exactamente con la bibliografía.
- **`referencias.bib`:** **32 fuentes primarias en BibTeX** con DOIs reales verificados vía `doi.org`.
- **`datapackage.json` y `CITATION.cff`:** Empaquetado bajo especificación *Frictionless Tabular Data Package* y citación nativa en GitHub (*Cite this repository*).
- **`validar_dataset.py` y `docs/ejemplo_analisis.py`:** Verificación de paridad CSV–JSON–Schema, llaves BibTeX e integridad referencial (con bandera opcional `--verify-dois`).

## Verificación local

```bash
python -m unittest discover -s tests -v
python validar_dataset.py --verify-dois
python docs/ejemplo_analisis.py
```
