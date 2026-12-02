# Hotel Revenue and Occupancy Analytics

Project 3 SQL starter. One simulated 100-room hotel, January 2024 through December 2025. Each row is a daily aggregate. The generator introduces out-of-service rooms, weekend and seasonal demand, and daily rate variation. Room revenue is in USD cents and excludes taxes and ancillary sales. The generated data does not represent a real hotel. Its price and demand patterns cannot establish pricing effects.

Open hotel.sqlite in DBeaver using a new SQLite connection. Run hotel_kpis.sql to calculate weighted occupancy, ADR and RevPAR for the full period. Run python generate.py to regenerate the SQLite table and CSV. There are no third-party dependencies.
