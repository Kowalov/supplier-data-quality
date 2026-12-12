import csv
from pathlib import Path


def load_suppliers(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def main() -> None:
    path = Path("data/suppliers.csv")
    suppliers = load_suppliers(path)
    print(f"Wczytano {len(suppliers)} dostawców")
    print("Pierwszy rekord:", suppliers[0])


if __name__ == "__main__":
    main()