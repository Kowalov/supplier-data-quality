import csv
from pathlib import Path
from collections import defaultdict


def load_suppliers(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

REQUIRED_FIELDS = ["name", "nip", "email"]


def find_missing_values(
    suppliers: list[dict[str, str]],
) -> list[dict[str, str]]:
    problems = []
    for supplier in suppliers:
        missing = [
            field for field in REQUIRED_FIELDS
            if not supplier.get(field, "").strip()
        ]
        if missing:
            problems.append({
                "supplier_id": supplier.get("supplier_id", ""),
                "missing_fields": ", ".join(missing),
            })
    return problems


def find_duplicates(
    suppliers: list[dict[str, str]],
) -> dict[str, list[str]]:
    by_nip: dict[str, list[str]] = defaultdict(list)
    for supplier in suppliers:
        nip = supplier.get("nip", "").strip()
        if nip:
            by_nip[nip].append(supplier.get("supplier_id", ""))
    return {nip: ids for nip, ids in by_nip.items() if len(ids) > 1}



def main() -> None:
    path = Path("data/suppliers.csv")
    try:
        suppliers = load_suppliers(path)
    except FileNotFoundError:
        print(f"Nie znaleziono pliku: {path}")
        return
    except (csv.Error, UnicodeDecodeError) as e:
        print(f"Nie udało się odczytać pliku: {e}")
        return

    print(f"Wczytano {len(suppliers)} dostawców")
    missing = find_missing_values(suppliers)
    duplicates = find_duplicates(suppliers)
    print(f"Rekordy z brakami: {len(missing)}")
    print(f"Zduplikowane NIP-y: {len(duplicates)}")

if __name__ == "__main__":
    main()