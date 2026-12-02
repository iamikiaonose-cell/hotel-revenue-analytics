from pathlib import Path
from datetime import date, timedelta
import csv
import random
import sqlite3

root = Path(__file__).resolve().parent
rng = random.Random(42)
rows = []
for offset in range(731):
    day = date(2024, 1, 1) + timedelta(days=offset)
    weekend = day.weekday() in (4, 5)
    peak = day.month in (6, 7, 8, 12)
    available = 100 - rng.randint(0, 5)
    demand = 60 + 14 * weekend + 12 * peak + rng.randint(-12, 12)
    sold = min(available, demand)
    rate_cents = 10500 + 2100 * weekend + 1800 * peak + rng.randint(-9, 9) * 100
    rows.append((day.isoformat(), available, sold, sold * rate_cents))

with sqlite3.connect(root / "hotel.sqlite") as db:
    db.execute("DROP TABLE IF EXISTS hotel_daily")
    db.execute("""
        CREATE TABLE hotel_daily (
          stay_date TEXT PRIMARY KEY,
          rooms_available INTEGER NOT NULL CHECK(rooms_available > 0),
          rooms_sold INTEGER NOT NULL CHECK(rooms_sold BETWEEN 0 AND rooms_available),
          revenue_cents INTEGER NOT NULL CHECK(revenue_cents >= 0)
        )
    """)
    db.executemany("INSERT INTO hotel_daily VALUES (?, ?, ?, ?)", rows)
    assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    assert db.execute("SELECT COUNT(*) FROM hotel_daily").fetchone() == (731,)
    print(db.execute((root / "hotel_kpis.sql").read_text()).fetchone())

with (root / "synthetic_hotel_daily.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["stay_date", "rooms_available", "rooms_sold", "revenue_cents"])
    writer.writerows(rows)
