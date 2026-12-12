"""Validador estructural, referencial y bibliográfico de dataset-neuromitos-apa7."""
import argparse
import csv
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def parse_bib_entries(bib_text):
    entries = {}
    pattern = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.S)
    matches = list(pattern.finditer(bib_text))
    for i, m in enumerate(matches):
        etype = m.group(1).lower()
        key = m.group(2).strip()
        assert key not in entries, f"Clave BibTeX duplicada: {key}"
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(bib_text)
        block = bib_text[start:end]
        doi_m = re.search(r"doi\s*=\s*\{([^}]+)\}", block)
        year_m = re.search(r"year\s*=\s*\{([^}]+)\}", block)
        title_m = re.search(r"title\s*=\s*\{([^}]+)\}", block)
        assert doi_m, f"Falta campo doi en @{etype}{{{key}}}"
        assert year_m, f"Falta campo year en @{etype}{{{key}}}"
        assert title_m, f"Falta campo title en @{etype}{{{key}}}"
        doi_val = doi_m.group(1).strip()
        assert doi_val.startswith("10."), f"DOI inválido en {key}: {doi_val}"
        entries[key] = {"type": etype, "doi": doi_val, "year": year_m.group(1).strip()}
    return entries


def validate_all():
    with open(os.path.join(HERE, "mitos_21.csv"), encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    with open(os.path.join(HERE, "mitos_21.json"), encoding="utf-8") as f:
        json_data = json.load(f)
    with open(os.path.join(HERE, "referencias.bib"), encoding="utf-8") as f:
        bib_text = f.read()
    with open(os.path.join(HERE, "datapackage.json"), encoding="utf-8") as f:
        dp = json.load(f)

    bib_entries = parse_bib_entries(bib_text)
    json_rows = json_data.get("mitos", [])

    assert len(csv_rows) == 21, f"Se esperaban 21 filas CSV, hay {len(csv_rows)}"
    assert len(json_rows) == 21, f"Se esperaban 21 elementos JSON, hay {len(json_rows)}"

    dp_fields = [x["name"] for x in dp["resources"][0]["schema"]["fields"]]
    assert list(csv_rows[0].keys()) == dp_fields, "Columnas de CSV desalineadas con datapackage.json"

    for r_csv, r_json in zip(csv_rows, json_rows):
        assert int(r_csv["id"]) == r_json["id"]
        assert r_csv["categoria"] == r_json["categoria"]
        assert r_csv["bulo_educativo"] == r_json["bulo_educativo"]
        assert r_csv["evidencia_cientifica"] == r_json["evidencia_cientifica"]
        assert r_csv["estrategia_aula"] == r_json["estrategia_aula"]
        assert r_csv["capitulos_libro"] == r_json["capitulos_libro"]
        assert r_csv["claves_bib"].split(";") == r_json["claves_bib"]
        assert len(r_json["claves_bib"]) >= 1, f"Mito {r_json['id']} sin citas"
        for cite_key in r_json["claves_bib"]:
            assert cite_key in bib_entries, f"Mito {r_json['id']} apunta a clave BibTeX inexistente: {cite_key}"

    return len(csv_rows), bib_entries


def verify_dois_online(bib_entries):
    for key, info in bib_entries.items():
        url = f"https://doi.org/api/handles/{info['doi']}"
        req = urllib.request.Request(url, headers={"User-Agent": "andialuis-dataset-validator/1.1"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            payload = json.loads(resp.read())
            assert payload.get("responseCode") == 1, f"DOI no resuelto en Handle API: {key} ({info['doi']})"


def main():
    parser = argparse.ArgumentParser(description="Valida dataset de 21 bulos educativos y referencias BibTeX")
    parser.add_argument("--verify-dois", action="store_true", help="Consulta en red la resolución de todos los DOIs")
    args = parser.parse_args()

    total_mitos, bib_entries = validate_all()
    if args.verify_dois:
        verify_dois_online(bib_entries)
        print(f"OK (con red): {total_mitos} mitos validados y {len(bib_entries)} DOIs resueltos en doi.org.")
    else:
        print(f"OK: {total_mitos} mitos validados (CSV == JSON == datapackage) y {len(bib_entries)} referencias BibTeX íntegras.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
