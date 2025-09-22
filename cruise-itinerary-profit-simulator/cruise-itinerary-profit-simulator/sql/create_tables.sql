CREATE TABLE ports (
  port_id INTEGER PRIMARY KEY,
  port_name TEXT,
  country TEXT,
  base_fee_per_call REAL,
  max_calls_per_day INTEGER,
  lat REAL,
  lon REAL
);

CREATE TABLE seasonality (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  port_id INTEGER,
  month INTEGER,
  demand_multiplier REAL
);
