import sqlite3

conn = sqlite3.connect("bus_booking.db")  # 1. Open (or create) the notebook file
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")
#Page 1 Trips
cursor.execute("""
CREATE TABLE IF NOT EXISTS trips (
    trip_id INTEGER PRIMARY KEY,
    source TEXT,
    destination TEXT,
    distance TEXT,
    duration TEXT,
    cost INTEGER,
    bus_num TEXT,
    timings TEXT
)
""")


#Page 2 Seats
cursor.execute("""
CREATE TABLE IF NOT EXISTS seats (
    seat_id INTEGER PRIMARY KEY AUTOINCREMENT,
    trip_id INTEGER,
    seat_num INTEGER,
    is_booked INTEGER DEFAULT 0,
    FOREIGN KEY (trip_id) REFERENCES trips(trip_id)
)
""")

#Page 3 bookings
cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    pnr TEXT PRIMARY KEY,
    trip_id INTEGER,
    seat_id INTEGER,
    passenger_name TEXT,
    passenger_phone TEXT,
    booked_time TEXT,
    status TEXT DEFAULT 'CONFIRMED',
    FOREIGN KEY (trip_id) REFERENCES trips(trip_id),
    FOREIGN KEY (seat_id) REFERENCES seats(seat_id)
)
""")

#Page 4 Waitlist
cursor.execute("""
CREATE TABLE IF NOT EXISTS waitlist (
    waitlist_id INTEGER PRIMARY KEY AUTOINCREMENT,
    trip_id INTEGER,
    passenger_name TEXT,
    passenger_phone TEXT,
    created_at TEXT,
    FOREIGN KEY (trip_id) REFERENCES trips(trip_id)
)
""")


conn.commit()
conn.close()
print("All 4 tables created successfully!")