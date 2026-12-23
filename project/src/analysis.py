import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")  # чтобы графики сохранялись без окна
import matplotlib.pyplot as plt

# Добавляем папку src в путь, чтобы импортировать load_data
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_data import load_csv, to_float, parse_date


# ---------- Функции анализа ----------

def count_rows(rows):
    return len(rows)


def total_sales(rows):
    return sum(to_float(r["Sales"]) for r in rows)


def sales_by_category(rows):
    result = {}
    for r in rows:
        cat = r["Category"]
        result[cat] = result.get(cat, 0.0) + to_float(r["Sales"])
    return result


def top_category(rows):
    by_cat = sales_by_category(rows)
    return max(by_cat, key=by_cat.get)


def sales_by_month(rows):
    result = {}
    for r in rows:
        year, month = parse_date(r["Order Date"])
        if month is None:
            continue
        key = f"{year}-{month:02d}"
        result[key] = result.get(key, 0.0) + to_float(r["Sales"])
    return result


def sales_by_city(rows):
    result = {}
    for r in rows:
        city = r["City"]
        result[city] = result.get(city, 0.0) + to_float(r["Sales"])
    return result


def compare_two_cities(rows, city1, city2):
    by_city = sales_by_city(rows)
    return by_city.get(city1, 0.0), by_city.get(city2, 0.0)


def avg_profit_per_unit(rows):
    """Число, которого нет в CSV: средняя прибыль на единицу товара."""
    values = []
    for r in rows:
        qty = to_float(r["Quantity"])
        profit = to_float(r["Profit"])
        if qty > 0:
            values.append(profit / qty)
    if not values:
        return 0.0
    return sum(values) / len(values)


def sales_by_month_name(rows):
    """Сумма продаж по названию месяца (для графика)."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    result = {m: 0.0 for m in months}
    for r in rows:
        _, month = parse_date(r["Order Date"])
        if month is None:
            continue
        result[months[month - 1]] += to_float(r["Sales"])
    return result

# ---------- NumPy блок ----------

def numpy_block(rows):
    values = np.array([to_float(r["Sales"]) for r in rows])
    lines = []
    lines.append(f"NumPy shape: {values.shape}")
    lines.append(f"NumPy mean: {values.mean():.2f}")
    lines.append(f"NumPy max: {values.max():.2f}")
    above_average = values[values > values.mean()]
    lines.append(f"Значений выше среднего: {len(above_average)}")

    table = np.array([
        [to_float(r["Sales"]), to_float(r["Quantity"])]
        for r in rows
    ])
    lines.append(f"Таблица shape: {table.shape}")
    lines.append(f"Первые 3 строки, 2 столбца:\n{table[:3, :2]}")
    return "\n".join(lines), values, table

# ---------- Графики ----------

def make_charts(rows, values, table, charts_dir):
    os.makedirs(charts_dir, exist_ok=True)

    # 1. Линия — продажи по месяцам
    monthly = sales_by_month_name(rows)
    months = list(monthly.keys())
    month_vals = [monthly[m] for m in months]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(months, month_vals, marker="o")
    ax.set_title("Продажи по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Сумма продаж")
    fig.savefig(os.path.join(charts_dir, "monthly_sales.png"),
                dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы — продажи по категориям
    by_cat = sales_by_category(rows)
    cats = list(by_cat.keys())
    cat_vals = [by_cat[c] for c in cats]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(cats, cat_vals)
    ax.set_ylim(bottom=0)
    ax.set_title("Продажи по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Сумма продаж")
    fig.savefig(os.path.join(charts_dir, "category_sales.png"),
                dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма — распределение Sales
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(values, bins=30)
    ax.set_title("Распределение продаж")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Частота")
    fig.savefig(os.path.join(charts_dir, "sales_histogram.png"),
                dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Scatter — Sales vs Quantity
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(table[:, 0], table[:, 1], alpha=0.6)
    ax.set_title("Связь Sales и Quantity")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Quantity")
    fig.savefig(os.path.join(charts_dir, "sales_vs_quantity.png"),
                dpi=160, bbox_inches="tight")
    plt.close(fig)


# ---------- Главная функция ----------

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "data", "source.csv")
    results_dir = os.path.join(base_dir, "results")
    charts_dir = os.path.join(base_dir, "charts")
    os.makedirs(results_dir, exist_ok=True)

    rows = load_csv(csv_path)

    # Выбираем два города для сравнения (можно заменить на любые из файла)
    city1, city2 = "New York", "Los Angeles"
    city1_sales, city2_sales = compare_two_cities(rows, city1, city2)

    monthly = sales_by_month(rows)
    # Берём январь первого встретившегося года
    jan_key = next((k for k in sorted(monthly) if k.endswith("-01")), None)
    jan_sales = monthly.get(jan_key, 0.0) if jan_key else 0.0

    lines = []
    lines.append(f"Строк в файле: {count_rows(rows)}")
    lines.append(f"Общая сумма Sales: {total_sales(rows):.2f}")
    lines.append(f"Самая доходная категория: {top_category(rows)}")
    lines.append(f"Sales в январе ({jan_key}): {jan_sales:.2f}")
    lines.append(f"Sales в {city1}: {city1_sales:.2f}")
    lines.append(f"Sales в {city2}: {city2_sales:.2f}")
    lines.append(f"Средняя прибыль на единицу: {avg_profit_per_unit(rows):.2f}")

    np_text, values, table = numpy_block(rows)
    lines.append("")
    lines.append("--- NumPy ---")
    lines.append(np_text)

    answers_path = os.path.join(results_dir, "answers.txt")
    with open(answers_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print("\n".join(lines))

    make_charts(rows, values, table, charts_dir)


if __name__ == "__main__":
    main()
