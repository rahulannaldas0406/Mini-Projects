import sqlite3

def get_connection():
    conn = sqlite3.connect("bus_booking.db",isolation_level=None)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def add_sample_bus():
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Save 1 bus trip (OR IGNORE skips it if trip 101 is already saved)
    cursor.execute("""
        INSERT OR IGNORE INTO trips (trip_id, source, destination, distance, duration, cost, bus_num, timings)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (101, "City A", "City B", "122KM", "3hrs", 200, "BUS-1234", "9:00 PM"))

    # 2. Add Seat 7 and Seat 8 only if this bus has no seats yet
    cursor.execute("SELECT COUNT(*) FROM seats WHERE trip_id = ?", (101,))
    seat_count = cursor.fetchone()[0]

    if seat_count == 0:
        cursor.execute("INSERT INTO seats (trip_id, seat_num) VALUES (?, ?)", (101, 7))
        cursor.execute("INSERT INTO seats (trip_id, seat_num) VALUES (?, ?)", (101, 8))

    conn.commit()
    conn.close()

def show_trip_details(trip_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Read 1 bus from the trips table
    cursor.execute("SELECT source, destination, duration, cost FROM trips WHERE trip_id = ?", (trip_id,))
    trip = cursor.fetchone()

    if not trip:
        print("Trip not found!")
        conn.close()
        return

    print(f"Route: {trip[0]} to {trip[1]} | Duration: {trip[2]} | Cost: {trip[3]}")

    # Read all seats for this bus from the seats table
    cursor.execute("SELECT seat_num, is_booked FROM seats WHERE trip_id = ?", (trip_id,))
    seats = cursor.fetchall()

    for seat_num, is_booked in seats:
        status = "BOOKED" if is_booked == 1 else "FREE"
        print(f"Seat {seat_num} -> {status}")

    conn.close()


def book_seat(trip_id, seat_num, passenger_name, passenger_phone):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 1. Lock the database so nobody else can book at the same second
        cursor.execute("BEGIN IMMEDIATE")

        # 2. Check if this seat exists and whether it is FREE (0) or BOOKED (1)
        cursor.execute(
            "SELECT seat_id, is_booked FROM seats WHERE trip_id = ? AND seat_num = ?",
            (trip_id, seat_num)
        )
        seat = cursor.fetchone()

        # Case A: Seat number does not exist on this bus
        if not seat:
            cursor.execute("ROLLBACK")
            print(f"Seat {seat_num} not found!")
            return

        seat_id, is_booked = seat

        # Case B: Seat is already BOOKED (1) -> put passenger in waitlist
        if is_booked == 1:
            cursor.execute("""
                INSERT INTO waitlist (trip_id, passenger_name, passenger_phone, created_at)
                VALUES (?, ?, ?, ?)
            """, (trip_id, passenger_name, passenger_phone, "8:35 PM"))

            cursor.execute("COMMIT")
            print(f"Seat {seat_num} is full! {passenger_name} added to Waitlist.")
            return

        # Case C: Seat is FREE (0) -> mark seat BOOKED and save the ticket
        cursor.execute("UPDATE seats SET is_booked = 1 WHERE seat_id = ?", (seat_id,))

        cursor.execute("SELECT COUNT(*) FROM bookings")
        total_bookings = cursor.fetchone()[0]
        pnr = f"PNR-{total_bookings + 1}"

        cursor.execute("""
            INSERT INTO bookings (pnr, trip_id, seat_id, passenger_name, passenger_phone, booked_time)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (pnr, trip_id, seat_id, passenger_name, passenger_phone, "8:30 PM"))

        cursor.execute("COMMIT")
        print(f"Booking Confirmed! {passenger_name} got Seat {seat_num} | PNR: {pnr}")

    except Exception as error:
        # Undo everything if any error happens above
        cursor.execute("ROLLBACK")
        print("Booking failed, changes undone:", error)

    finally:
        # Always close the database at the end
        conn.close()
        
#run and check
add_sample_bus()
book_seat(101, 7, "Ravi", "9876543210")    # Books Seat 7 -> PNR-1
book_seat(101, 7, "Priya", "9123456789")   # Seat 7 is full -> Waitlist
show_trip_details(101)