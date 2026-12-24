from load_data import load, root
from arrays import summary


def mean(nums):
    return sum(nums) / len(nums)


def by_region(rows):
    groups = {}
    for row in rows:
        region = row["region"]
        if region not in groups:
            groups[region] = []
        groups[region].append(row["score"])

    scores = {}
    for region, nums in groups.items():
        scores[region] = mean(nums)
    return scores


def analyze(rows):
    scores = [row["score"] for row in rows]
    widths = [row["high"] - row["low"] for row in rows]
    regions = by_region(rows)
    best = max(regions, key=regions.get)
    west = regions["Western Europe"]
    east = regions["East Asia"]
    lines = [
        f"Строк без заголовка: {len(rows)}",
        f"Средний балл стран: {mean(scores):.3f}",
        f"Первое место: {rows[0]['name']} ({scores[0]:.3f})",
        f"Регион с наибольшим средним баллом: {best} ({regions[best]:.3f})",
        f"Западная Европа: {west:.3f}",
        f"Восточная Азия: {east:.3f}",
        f"Разница средних баллов (Западная Европа минус Восточная Азия): {west - east:.3f}",
        f"Средняя ширина 95%-го доверительного интервала: {mean(widths):.3f} балла",
        "",
        "Средний балл по регионам"
    ]
    for region in sorted(regions, key=regions.get, reverse=True):
        lines.append(f"{region}: {regions[region]:.3f}")
    lines.append("\nМесто | Страна | Балл")
    for pos, row in enumerate(rows, 1):
        lines.append(f"{pos} | {row['name']} | {row['score']:.3f}")
    return "\n".join(lines)


def save(text):
    print(text)
    folder = root / "results"
    folder.mkdir(exist_ok=True)
    (folder / "answers.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    rows = load()
    save(analyze(rows) + "\n\n" + summary(rows))

