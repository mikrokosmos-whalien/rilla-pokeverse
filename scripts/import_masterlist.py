#!/usr/bin/env python3
"""Convert the Pokéverse masterlist workbook to validated JSON data files."""
import argparse
import json
from datetime import date, datetime
from pathlib import Path
from openpyxl import load_workbook

COLLECTION_MAP = {
    "ID": "id", "Pokémon": "pokemon", "CP": "cp", "Form": "form", "Size": "size",
    "Attack": "attack", "Defence": "defence", "HP IV": "hpIV", "Status": "status",
    "Role": "role", "Notes": "notes", "Source": "source",
}
EVOLUTION_MAP = {
    "Snapshot ID": "snapshotId", "Pokémon": "pokemon", "CP": "cp", "Visible flags": "visibleFlags",
    "Review category": "reviewCategory", "Next step": "nextStep", "Evolution status": "evolutionStatus",
    "Source screenshot": "sourceScreenshot",
}

def clean(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value

def read_sheet(ws, header_row, mapping, source_field):
    headers = [c.value for c in ws[header_row]]
    missing = [h for h in mapping if h not in headers]
    if missing:
        raise ValueError(f"{ws.title}: missing columns: {missing}")
    positions = {name: headers.index(name) for name in mapping}
    result = []
    for row_num, row in enumerate(ws.iter_rows(min_row=header_row + 1, values_only=True), start=header_row + 1):
        if row[positions[next(iter(mapping))]] is None:
            continue
        item = {out: clean(row[pos]) for name, out in mapping.items() if (pos := positions[name]) is not None}
        item[source_field] = row_num
        result.append(item)
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    wb_values = load_workbook(args.workbook, data_only=True, read_only=False)
    wb_formulas = load_workbook(args.workbook, data_only=False, read_only=False)
    collection = read_sheet(wb_values["Collection"], 4, COLLECTION_MAP, "sourceRow")
    candidates = read_sheet(wb_values["Evolution candidates"], 4, EVOLUTION_MAP, "sourceRow")
    formula_ws = wb_formulas["Collection"]
    for item in collection:
        row = item.pop("sourceRow")
        ivs = [item[k] for k in ("attack", "defence", "hpIV")]
        item["ivPercent"] = round(sum(ivs) / 45, 10) if all(isinstance(x, (int, float)) for x in ivs) else None
        item["sourceRow"] = row
        cached = wb_values["Collection"].cell(row, 9).value
        if cached is not None and item["ivPercent"] is not None and abs(cached - item["ivPercent"]) > 1e-9:
            raise ValueError(f"IV mismatch in Collection row {row}: cached={cached}, calculated={item['ivPercent']}")
    for items, key, label in ((collection, "id", "collection"), (candidates, "snapshotId", "evolution candidates")):
        ids = [x[key] for x in items]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate IDs in {label}")
    if len(collection) != 89 or len(candidates) != 156:
        raise ValueError(f"Unexpected record counts: collection={len(collection)}, candidates={len(candidates)}")
    metadata = {"sourceWorkbook": args.workbook.name, "sourceVersion": "1.6", "importedAt": date.today().isoformat()}
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "collection.json").write_text(json.dumps({"metadata": {**metadata, "sourceSheet": "Collection", "recordCount": len(collection)}, "records": collection}, ensure_ascii=False, indent=2) + "\n")
    (args.out / "evolution-candidates.json").write_text(json.dumps({"metadata": {**metadata, "sourceSheet": "Evolution candidates", "recordCount": len(candidates), "inventoryNote": "Screenshot snapshot; kept separate from owned collection records."}, "records": candidates}, ensure_ascii=False, indent=2) + "\n")
    print(f"Validated {len(collection)} collection records and {len(candidates)} evolution snapshots; IDs unique; cached IV values match calculations.")

if __name__ == "__main__":
    main()
