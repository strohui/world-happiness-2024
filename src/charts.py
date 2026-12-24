import matplotlib.pyplot as plt

from analysis import by_region
from load_data import load, root


blue = "#28548a"
green = "#008577"


def save(fig, ax, name, title, x, y):
    ax.set_title(title, loc="left", fontsize=15, pad=15)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    folder = root / "charts"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def trend():
    years = []
    scores = []
    with open(root / "data/finland.csv", encoding="utf-8") as file:
        file.readline()
        for line in file:
            year, score = line.strip().split(",")
            years.append(int(year))
            scores.append(float(score))
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(years, scores, marker="o", color=green, linewidth=2)
    ax.set_xticks(years)
    save(fig, ax, "finland.png", "Финляндия · оценка жизни за три года",
         "Последний год трёхлетнего периода", "Средний балл")


def bars(rows):
    avg = by_region(rows)
    names = sorted(avg, key=avg.get)
    scores = [avg[name] for name in names]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(names, scores, color=blue)
    ax.set_xlim(left=0)
    save(fig, ax, "regions.png", "Средняя оценка жизни по регионам",
         "Средний балл стран", "Регион")


def hist(rows):
    scores = [row["score"] for row in rows]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(scores, bins=range(1, 10), color=green, edgecolor="white")
    save(fig, ax, "hist.png", "Распределение оценок жизни",
         "Балл страны", "Число стран")


def scatter(rows):
    support = []
    scores = []
    for row in rows:
        if row["support"] is not None:
            support.append(row["support"])
            scores.append(row["score"])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(support, scores, color=blue, alpha=0.7)
    save(fig, ax, "support.png", "Социальная поддержка и оценка жизни",
         "Вклад социальной поддержки, баллы", "Оценка жизни, баллы")


if __name__ == "__main__":
    data = load()
    trend()
    bars(data)
    hist(data)
    scatter(data)

