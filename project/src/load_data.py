import csv

from datetime import datetime


def load_csv(filepath):
    """Читает CSV-файл и возвращает список словарей (по одной записи на строку)."""
    rows = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def to_float(value):
    """Безопасно преобразует строку в float."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def parse_date(date_str):
    """Разбирает дату и возвращает (год, месяц).
    Поддерживает DD-MM-YYYY, MM/DD/YYYY, YYYY-MM-DD и др."""
    date_str = date_str.strip()
    for fmt in ("%d-%m-%Y", "%m/%d/%Y", "%Y-%m-%d",
                "%d/%m/%Y", "%m-%d-%Y", "%d.%m.%Y"):
        try:
            dt = datetime.strptime(date_str, fmt)
            return dt.year, dt.month
        except ValueError:
            continue
    return None, None
