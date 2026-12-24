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

def cancel_booking(pnr):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 1. Lock the database while cancelling and checking waitlist
        cursor.execute("BEGIN IMMEDIATE")

        # 2. Find the booking using its PNR
        cursor.execute(
            "SELECT trip_id, seat_id, passenger_name, status FROM bookings WHERE pnr = ?",
            (pnr,)
        )
        booking = cursor.fetchone()

        if not booking:
            cursor.execute("ROLLBACK")
            print(f"Booking {pnr} not found!")
            return

        trip_id, seat_id, passenger_name, status = booking

        if status == "CANCELLED":
            cursor.execute("ROLLBACK")
            print(f"Booking {pnr} is already cancelled!")
            return

        # 3. Mark the old ticket as CANCELLED
        cursor.execute("UPDATE bookings SET status = 'CANCELLED' WHERE pnr = ?", (pnr,))

        # 4. Check who is FIRST in line on the waitlist for this bus (FIFO)
        cursor.execute("""
            SELECT waitlist_id, passenger_name, passenger_phone
            FROM waitlist
            WHERE trip_id = ?
            ORDER BY waitlist_id ASC
            LIMIT 1
        """, (trip_id,))
        next_person = cursor.fetchone()

        # Case A: Someone is waiting -> give them this exact seat with a new PNR
        if next_person:
            waitlist_id, next_name, next_phone = next_person

            cursor.execute("SELECT COUNT(*) FROM bookings")
            total_bookings = cursor.fetchone()[0]
            new_pnr = f"PNR-{total_bookings + 1}"

            cursor.execute("""
                INSERT INTO bookings (pnr, trip_id, seat_id, passenger_name, passenger_phone, booked_time)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (new_pnr, trip_id, seat_id, next_name, next_phone, "8:40 PM"))

            # Remove the promoted person from the waitlist
            cursor.execute("DELETE FROM waitlist WHERE waitlist_id = ?", (waitlist_id,))

            cursor.execute("COMMIT")
            print(f"{pnr} ({passenger_name}) cancelled.")
            print(f"Waitlist Auto-Promotion! {next_name} got the seat | New PNR: {new_pnr}")

        # Case B: Nobody is waiting -> make the seat FREE (0) again
        else:
            cursor.execute("UPDATE seats SET is_booked = 0 WHERE seat_id = ?", (seat_id,))
            cursor.execute("COMMIT")
            print(f"{pnr} ({passenger_name}) cancelled. Seat is now FREE.")

    except Exception as error:
        cursor.execute("ROLLBACK")
        print("Cancellation failed, changes undone:", error)

    finally:
        conn.close()

def run_menu():
    trip_id = 101  # Keeps our default bus ID in one place

    while True:
        print("\n===== BUS SEAT BOOKING SYSTEM =====")
        print("1. Show Trip & Seats")
        print("2. Book a Seat")
        print("3. Cancel a Booking")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            show_trip_details(trip_id)

        elif choice == "2":
            show_trip_details(trip_id)
            try:
                seat_num = int(input("Enter Seat Number to book: ").strip())
            except ValueError:
                print("Please enter a valid number for the seat.")
                continue

            name = input("Enter Passenger Name: ").strip()
            phone = input("Enter Phone Number: ").strip()

            if not name or not phone:
                print("Name and phone number cannot be empty.")
                continue

            book_seat(trip_id, seat_num, name, phone)

        elif choice == "3":
            pnr = input("Enter PNR to cancel (e.g. PNR-1): ").strip().upper()
            cancel_booking(pnr)

        elif choice == "4":
            print("Goodbye! All data is safely saved in bus_booking.db.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

# Start the app
add_sample_bus()
run_menu()


# #run and check
# add_sample_bus()
# # book_seat(101, 7, "Ravi", "9876543210")    # Books Seat 7 -> PNR-1
# # book_seat(101, 7, "Priya", "9123456789")   # Seat 7 is full -> Waitlist
# cancel_booking("PNR-1")
# show_trip_details(101)