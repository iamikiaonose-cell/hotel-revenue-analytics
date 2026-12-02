# Hotel Revenue and Occupancy Analytics

[Open the live hotel revenue and occupancy dashboard](https://iamikiaonose-cell.github.io/hotel-revenue-analytics/hotel_dashboard.html)

This project uses 731 days of synthetic data from a simulated 100-room hotel.
It calculates occupancy, average daily rate, and revenue per available room
in SQLite, forecasts 28 days of occupancy in Python, and compares room
revenue under three assumed booking increases for a 10% rate discount.

Open hotel.sqlite in DBeaver using a new SQLite connection. Run hotel_kpis.sql to calculate weighted occupancy, ADR and RevPAR for the full period. Run python generate.py to regenerate the SQLite table and CSV. generate.py uses only Python’s standard library. The forecast notebook uses pandas, NumPy, and Plotly.
