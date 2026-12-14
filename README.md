# Rilla’s Pokéverse

Pokémon Collection HQ: a personal collection-management dashboard for Pokémon GO.

## Data foundation

- `data/collection.json` is the canonical specimen inventory. It retains transferred records for history; blank IV values remain unknown.
- `data/evolution-candidates.json` preserves screenshot-based candidate snapshots separately, so they are not counted as owned Pokémon.
- `scripts/import_masterlist.py` converts the source workbook into these JSON files and validates record counts, unique IDs, and IV calculations.

## Migration status

Imported from `Pokemon_GO_Masterlist_v1_6.xlsx` on 14 Dec 2026. Validation confirmed 89 collection records and 156 evolution snapshots, with unique IDs and IV values matching the workbook.

## Planned next

Build the mobile-friendly dashboard after the data update workflow is established.
