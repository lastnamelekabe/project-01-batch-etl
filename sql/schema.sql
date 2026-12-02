CREATE TABLE IF NOT EXISTS weather_daily (
    city text,
    day date,
    temp_max real,
    temp_min real,
    precip_mm real,
    PRIMARY KEY (city, day)
);
