SELECT
    COUNT(*) AS days,
    SUM(rooms_available) AS available_room_nights,
    SUM(rooms_sold) AS sold_room_nights,
    ROUND(100.0 * SUM(rooms_sold) / SUM(rooms_available), 2) AS occupancy_pct,
    ROUND(SUM(revenue_cents) / 100.0 / NULLIF(SUM(rooms_sold), 0), 2) AS adr_usd,
    ROUND(SUM(revenue_cents) / 100.0 / SUM(rooms_available), 2) AS revpar_usd
FROM hotel_daily;
