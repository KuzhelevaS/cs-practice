import csv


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
    """Разбирает дату вида 'MM/DD/YYYY' или 'YYYY-MM-DD' и возвращает (год, месяц)."""
    date_str = date_str.strip()
    if "/" in date_str:
        parts = date_str.split("/")
        # MM/DD/YYYY
        month, day, year = int(parts[0]), int(parts[1]), int(parts[2])
    elif "-" in date_str:
        parts = date_str.split("-")
        # YYYY-MM-DD
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
    else:
        return None, None
    return year, month
