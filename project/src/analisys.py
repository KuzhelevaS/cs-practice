import os
import sys

import numpy as np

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
