class Route:
    def __init__(self, source, destination, distance, duration, cost):
        self.source = source
        self.destination = destination
        self.distance = distance
        self.duration = duration
        self.cost = cost


    

class Trip:
    def __init__(self, trip_id, route, bus_num, timings):
        self.trip_id = trip_id
        self.route = route
        self.bus_num = bus_num
        self.timings = timings
        self.seats = []  # Starts empty; we will add Seat objects here


class Seat:
    def __init__(self, seat_num):
        self.seat_num = seat_num
        self.is_booked = False  # Every new seat starts as FREE


class Passenger:
    def __init__(self, p_name, ph_no):
        self.p_name = p_name
        self.ph_no = ph_no

p1=Passenger("Ravi","9876543210")
print(p1.p_name)
print(p1.ph_no)


class Booking:
    def __init__(self, pnr, passenger, trip, seat, booked_time):
        self.pnr = pnr
        self.passenger = passenger
        self.trip = trip
        self.seat = seat
        self.booked_time = booked_time
        self.status = "CONFIRMED"  # Every new booking starts as CONFIRMED