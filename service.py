from datetime import date

from models import Booking, Passenger, Trip
from storage import load_all, save_all
from validators import (
    validate_date,
    validate_email,
    validate_id,
    validate_mobile,
    validate_positive_float,
    validate_positive_int,
    validate_text,
    validate_time,
)


class ReservationService:
    def __init__(self):
        self.trips, self.passengers, self.bookings = load_all()

    def save(self):
        save_all(self.trips, self.passengers, self.bookings)

    # --- Trips ---
    def add_trip(
        self,
        trip_id,
        source,
        destination,
        travel_date,
        departure_time,
        total_seats,
        fare,
    ):
        trip_id = validate_id(trip_id, "TR")
        source = validate_text(source, "Source")
        destination = validate_text(destination, "Destination")
        if source.lower() == destination.lower():
            raise ValueError("Source and destination cannot be the same.")
        travel_date = validate_date(travel_date)
        departure_time = validate_time(departure_time)
        total_seats = validate_positive_int(total_seats, "Total seats")
        fare = validate_positive_float(fare, "Fare")

        if trip_id in self.trips:
            raise ValueError(f"Trip {trip_id} already exists.")

        trip = Trip(
            trip_id,
            source,
            destination,
            travel_date,
            departure_time,
            total_seats,
            fare,
        )
        self.trips[trip_id] = trip
        self.save()
        return trip

    def view_trips(self):
        return list(self.trips.values())

    def search_trips(self, source="", destination="", travel_date=""):
        src = source.strip().lower()
        dst = destination.strip().lower()
        dt = validate_date(travel_date) if travel_date.strip() else ""

        matches = []
        for trip in self.trips.values():
            if src and src not in trip.source.lower():
                continue
            if dst and dst not in trip.destination.lower():
                continue
            if dt and trip.travel_date != dt:
                continue
            matches.append(trip)
        return matches

    def update_trip(
        self,
        trip_id,
        source=None,
        destination=None,
        travel_date=None,
        departure_time=None,
        total_seats=None,
        fare=None,
    ):
        trip_id = validate_id(trip_id, "TR")
        if trip_id not in self.trips:
            raise ValueError(f"Trip {trip_id} not found.")

        trip = self.trips[trip_id]
        clean_source = validate_text(source, "Source") if source is not None else None
        clean_dest = (
            validate_text(destination, "Destination")
            if destination is not None
            else None
        )
        final_source = clean_source if clean_source is not None else trip.source
        final_dest = clean_dest if clean_dest is not None else trip.destination
        if final_source.lower() == final_dest.lower():
            raise ValueError("Source and destination cannot be the same.")

        clean_date = (
            validate_date(travel_date) if travel_date is not None else None
        )
        clean_time = (
            validate_time(departure_time) if departure_time is not None else None
        )
        clean_seats = (
            validate_positive_int(total_seats, "Total seats")
            if total_seats is not None
            else None
        )
        clean_fare = (
            validate_positive_float(fare, "Fare") if fare is not None else None
        )

        trip.update_details(
            source=clean_source,
            destination=clean_dest,
            travel_date=clean_date,
            departure_time=clean_time,
            total_seats=clean_seats,
            fare=clean_fare,
        )
        self.save()
        return trip

    def cancel_trip(self, trip_id):
        trip_id = validate_id(trip_id, "TR")
        if trip_id not in self.trips:
            raise ValueError(f"Trip {trip_id} not found.")

        trip = self.trips[trip_id]
        trip.cancel()

        cancelled_count = 0
        for booking in self.bookings.values():
            if booking.trip_id == trip_id and booking.status == "CONFIRMED":
                booking.cancel()
                trip.release_seat(booking.seat_number)
                cancelled_count += 1

        self.save()
        return cancelled_count

    # --- Passengers ---
    def register_passenger(self, passenger_id, name, mobile, email):
        passenger_id = validate_id(passenger_id, "PS")
        name = validate_text(name, "Name")
        mobile = validate_mobile(mobile)
        email = validate_email(email)

        if passenger_id in self.passengers:
            raise ValueError(f"Passenger {passenger_id} already exists.")

        passenger = Passenger(passenger_id, name, mobile, email)
        self.passengers[passenger_id] = passenger
        self.save()
        return passenger

    def view_passengers(self):
        return list(self.passengers.values())

    def search_passengers(self, query):
        q = validate_text(query, "Search query").lower()
        return [
            p
            for p in self.passengers.values()
            if q in p.passenger_id.lower()
            or q in p.name.lower()
            or q in p.mobile
            or q in p.email.lower()
        ]

    # --- Bookings ---
    def book_ticket(
        self, booking_id, passenger_id, trip_id, seat_number, booking_date=None
    ):
        booking_id = validate_id(booking_id, "BK")
        passenger_id = validate_id(passenger_id, "PS")
        trip_id = validate_id(trip_id, "TR")
        seat_number = validate_positive_int(seat_number, "Seat number")
        booking_date = (
            date.today().isoformat()
            if booking_date is None
            else validate_date(booking_date)
        )

        if booking_id in self.bookings:
            raise ValueError(f"Booking {booking_id} already exists.")
        if passenger_id not in self.passengers:
            raise ValueError(f"Passenger {passenger_id} not found.")
        if trip_id not in self.trips:
            raise ValueError(f"Trip {trip_id} not found.")

        trip = self.trips[trip_id]
        trip.reserve_seat(seat_number)
        booking = Booking(
            booking_id, passenger_id, trip_id, seat_number, booking_date, trip.fare
        )
        self.bookings[booking_id] = booking
        self.save()
        return booking

    def view_booking(self, booking_id):
        booking_id = validate_id(booking_id, "BK")
        if booking_id not in self.bookings:
            raise ValueError(f"Booking {booking_id} not found.")
        return self.bookings[booking_id]

    def cancel_booking(self, booking_id):
        booking_id = validate_id(booking_id, "BK")
        if booking_id not in self.bookings:
            raise ValueError(f"Booking {booking_id} not found.")

        booking = self.bookings[booking_id]
        booking.cancel()
        trip = self.trips.get(booking.trip_id)
        if trip is not None:
            trip.release_seat(booking.seat_number)

        self.save()
        return booking

    def view_passenger_bookings(self, passenger_id):
        passenger_id = validate_id(passenger_id, "PS")
        if passenger_id not in self.passengers:
            raise ValueError(f"Passenger {passenger_id} not found.")
        return [
            b for b in self.bookings.values() if b.passenger_id == passenger_id
        ]

    def check_available_seats(self, trip_id):
        trip_id = validate_id(trip_id, "TR")
        if trip_id not in self.trips:
            raise ValueError(f"Trip {trip_id} not found.")
        return self.trips[trip_id].available_seat_numbers()

    # --- Reports ---
    def report_available_seats(self):
        return [
            {
                "trip_id": t.trip_id,
                "route": f"{t.source} -> {t.destination}",
                "travel_date": t.travel_date,
                "status": t.status,
                "available_count": t.available_seats,
                "available_seats": t.available_seat_numbers(),
            }
            for t in self.trips.values()
        ]

    def report_trip_bookings(self, trip_id):
        trip_id = validate_id(trip_id, "TR")
        if trip_id not in self.trips:
            raise ValueError(f"Trip {trip_id} not found.")
        return [b for b in self.bookings.values() if b.trip_id == trip_id]

    def report_passenger_history(self, passenger_id):
        return self.view_passenger_bookings(passenger_id)

    def report_cancelled_bookings(self):
        return [
            b for b in self.bookings.values() if b.status == "CANCELLED"
        ]

    def report_revenue(self):
        confirmed = [
            b for b in self.bookings.values() if b.status == "CONFIRMED"
        ]
        return {
            "confirmed_count": len(confirmed),
            "total_revenue": sum(b.fare for b in confirmed),
        }
