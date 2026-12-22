class Route:
    def __init__(self, source, destination, distance, duration, cost):
        self.source = source
        self.destination = destination
        self.distance = distance
        self.duration = duration
        self.cost = cost
r1 = Route("Sircilla", "Hyderabad", "122KM", "3hrs", 200)

class Seat:
    def __init__(self, seat_num):
        self.seat_num = seat_num
        self.is_booked = False  # Every new seat starts as FREE
s1 = Seat(7)

class Trip:
    def __init__(self, trip_id, route, bus_num, timings):
        self.trip_id = trip_id
        self.route = route
        self.bus_num = bus_num
        self.timings = timings
        self.seats = []  # Starts empty; we will add Seat objects here
t1 = Trip(101, r1, "TS09-1234", "9:00 PM")
t1.seats.append(s1)
# print(t1.bus_num)
# print(t1.route.source)
# print(t1.route.cost)



class Passenger:
    def __init__(self, p_name, ph_no):
        self.p_name = p_name
        self.ph_no = ph_no

p1=Passenger("Ravi","9876543210")
# print("Name",p1.p_name)
# print("Pho.no",p1.ph_no)
# print("Seat No",s1.seat_num)
# print("From",r1.source)
# print("To",r1.destination)
# print("Distance",r1.distance)
# print("Duration",r1.duration)
# print("Cost",r1.cost)

class Booking:
    def __init__(self, pnr, passenger, trip, seat, booked_time):
        self.pnr = pnr
        self.passenger = passenger
        self.trip = trip
        self.seat = seat
        self.booked_time = booked_time
        self.status = "CONFIRMED"  # Every new booking starts as CONFIRMED
b1=Booking("PNR-101",p1,t1,s1,"8:30")


class BookingSystem:
    def __init__(self):
        self.bookings=[]
        self.waitlist=[]

    def show_trip_details(self,trip):
        print("Route:", trip.route.source, "to", trip.route.destination)
        print("Duration:", trip.route.duration, "| Cost:", trip.route.cost)

        for seat in trip.seats:
            if seat.is_booked:
                print("Seat", seat.seat_num, "-> BOOKED")
            else:
                print("Seat", seat.seat_num, "-> FREE")


    def book_seat(self, trip, passenger, seat_num):

        for seat in trip.seats:
            if seat.seat_num==seat_num:
                if seat.is_booked:
                    self.waitlist.append(passenger)
                    print(
                        "Seat", seat_num, "is full!",
                        passenger.p_name, "added to Waitlist (Position:", len(self.waitlist), ")"
                    )
                    return
                
                seat.is_booked=True
                pnr = f"PNR-{len(self.bookings) + 1}"       
                ticket = Booking(pnr, passenger, trip, seat, "8:30 PM")
                self.bookings.append(ticket)
                print("Booking Confirmed! Your PNR is:", pnr)
                return
        print("Seat", seat_num, "not found!")


    def cancel_booking(self, pnr):
        for ticket in self.bookings:
            if ticket.pnr == pnr:
                if ticket.status == "CANCELLED":
                    print("This ticket is already cancelled!")
                    return

                # 1. Cancel the old ticket
                ticket.status = "CANCELLED"
                print(pnr, "cancelled for", ticket.passenger.p_name)

                # 2. Check if someone is waiting in line (FIFO)
                if len(self.waitlist) > 0:
                    next_passenger = self.waitlist.pop(0)  # First person in line
                    new_pnr = f"PNR-{len(self.bookings) + 1}"
                    new_ticket = Booking(new_pnr, next_passenger, ticket.trip, ticket.seat, "8:30 PM")
                    self.bookings.append(new_ticket)
                    print(
                        "Auto-promoted", next_passenger.p_name,
                        "to Seat", ticket.seat.seat_num, "| New PNR:", new_pnr
                    )
                else:
                    # Nobody waiting -> make the chair free again
                    ticket.seat.is_booked = False
                    print("Seat", ticket.seat.seat_num, "is now FREE")
                return

        print("PNR", pnr, "not found!")

r1 = Route("Sircilla", "Hyderabad", "122KM", "3hrs", 200)
t1 = Trip(101, r1, "TS09-1234", "9:00 PM")
s1 = Seat(7)
t1.seats.append(s1)

p1 = Passenger("Ravi", "9876543210")
p2 = Passenger("Priya", "9123456789")
p3 = Passenger("Amit", "9000011111")

system = BookingSystem()
system.book_seat(t1, p1, 7)      # Ravi gets PNR-1
system.book_seat(t1, p2, 7)      # Priya -> Waitlist Position 1
system.book_seat(t1, p3, 7)      # Amit  -> Waitlist Position 2
system.cancel_booking("PNR-1")   # Ravi cancels -> Priya gets Seat 7 (PNR-2)!

#<-------Completed------->

