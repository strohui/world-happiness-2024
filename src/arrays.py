import numpy as np


def summary(rows):
    scores = np.array([row["score"] for row in rows])
    avg = np.mean(scores)
    above = scores[scores > avg]
    table = np.array([[row["low"], row["high"]] for row in rows])
    return "\n".join([
        "NumPy",
        f"Форма массива баллов: {scores.shape}",
        f"Средний балл: {avg:.3f}",
        f"Максимальный балл: {np.max(scores):.3f}",
        f"Стран с баллом выше среднего: {len(above)}",
        f"Форма таблицы границ интервалов: {table.shape}",
        "Первые три строки (нижняя и верхняя границы):",
        str(table[:3, :2])
    ])

