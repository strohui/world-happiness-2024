from pathlib import Path


root = Path(__file__).resolve().parent.parent


def load():
    rows = []
    with open(root / "data/source.csv", encoding="utf-8-sig") as file:
        file.readline()
        for line in file:
            if not line.strip():
                continue
            cols = line.strip().split(",")
            rows.append({
                "name": cols[0],
                "region": cols[1],
                "score": float(cols[2]),
                "high": float(cols[3]),
                "low": float(cols[4]),
                "support": float(cols[6]) if cols[6] else None
            })
    return rows

