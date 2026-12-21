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
print(t1.bus_num)
print(t1.route.source)
print(t1.route.cost)



class Passenger:
    def __init__(self, p_name, ph_no):
        self.p_name = p_name
        self.ph_no = ph_no

p1=Passenger("Ravi","9876543210")
print("Name",p1.p_name)
print("Pho.no",p1.ph_no)
print("Seat No",s1.seat_num)
print("From",r1.source)
print("To",r1.destination)
print("Distance",r1.distance)
print("Duration",r1.duration)
print("Cost",r1.cost)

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
        self.booking=[]
        self.waitlist=[]

    def show_trip_details(self,trip):
        print(trip.route.source)
        print(trip.route.destination)
        print(trip.route.duration)
        print(trip.route.cost)

        for seat in trip.seats:
            if seat.is_booked :
                print("BOOKED")
            else:
                print("FREE",seat.seat_num)
    def book_seat(self, trip, passenger, seat_num):

        for seat in trip.seats:
            if seat.seat_num==seat.num:
                if seat.is_booked:
                    print("Seat already Booked")
                    