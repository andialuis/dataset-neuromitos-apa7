# Dataset Abierto: 21 Bulos Educativos y Referencias Verificadas (APA 7 / BibTeX)

[![DOIs Verificados](https://img.shields.io/badge/32_DOIs-Verificados-059669.svg)](referencias.bib)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-059669.svg)](LICENSE)

Base de datos abierta y validada del **Apéndice I** de [*Didáctica con Viveza Criolla*](https://andialuis.com/libro), pensada para **tesistas de posgrado (UAGRM / UCB)**, formadores e investigadores en pedagogía y ciencia cognitiva.

## Contenido y estándares incluidos (v1.1)

- **`mitos_21.csv` y `mitos_21.json`:** Los 21 núcleos completos enriquecidos con `categoria` pedagógica y `claves_bib` vinculadas exactamente con la bibliografía.
- **`referencias.bib`:** **32 fuentes primarias en BibTeX** con DOIs reales verificados vía `doi.org`.
- **`datapackage.json` y `CITATION.cff`:** Empaquetado bajo especificación *Frictionless Tabular Data Package* y citación nativa en GitHub (*Cite this repository*).
- **`validar_dataset.py` y `docs/ejemplo_analisis.py`:** Verificación de paridad CSV–JSON–Schema, llaves BibTeX e integridad referencial (con bandera opcional `--verify-dois`).

## Uso rápido en investigación

### Python (`csv` / `pandas`)
```python
import csv
with open("mitos_21.csv", encoding="utf-8") as f:
    mitos = list(csv.DictReader(f))
print(len(mitos), mitos[0]["categoria"], mitos[0]["claves_bib"])
```

### R (`readr`)
```r
mitos <- readr::read_csv("mitos_21.csv", locale = readr::locale(encoding = "UTF-8"))
table(mitos$categoria)
```

### Zotero / Mendeley / JabRef
Importa directamente [`referencias.bib`](referencias.bib) (*Archivo → Importar → BibTeX*) para cargar las **32 fuentes primarias con DOI verificado**.

## Cómo citar este dataset

También puedes usar el botón **«Cite this repository»** de GitHub (alimentado por [`CITATION.cff`](CITATION.cff)).

- **APA 7:** Andia Valverde, L. A. (2026). *Dataset de 21 bulos educativos y referencias verificadas (Didáctica con Viveza Criolla)* (v1.1.0) [Conjunto de datos]. GitHub. https://github.com/andialuis/dataset-neuromitos-apa7
- **BibTeX:**
```bibtex
@dataset{andia_valverde_2026_neuromitos,
  author  = {Andia Valverde, Luis Alfredo},
  title   = {Dataset de 21 bulos educativos y referencias verificadas (Didáctica con Viveza Criolla)},
  year    = {2026},
  version = {1.1.0},
  url     = {https://github.com/andialuis/dataset-neuromitos-apa7},
  license = {MIT}
}
```

## Verificación local

```bash
python -m unittest discover -s tests -v
python validar_dataset.py --verify-dois
python docs/ejemplo_analisis.py
```
