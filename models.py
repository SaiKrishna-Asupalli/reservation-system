
TRIP_STATUSES = ("ACTIVE", "CANCELLED")
BOOKING_STATUSES = ("CONFIRMED", "CANCELLED")


class Trip:
    def __init__(
        self,
        trip_id: str,
        source: str,
        destination: str,
        travel_date: str,
        departure_time: str,
        total_seats: int,
        fare: float,
        status: str = "ACTIVE",
        booked_seats=None,
    ):
        if status not in TRIP_STATUSES:
            raise ValueError(f"Invalid trip status: {status}")

        self.trip_id = trip_id
        self.source = source
        self.destination = destination
        self.travel_date = travel_date
        self.departure_time = departure_time
        self.total_seats = total_seats
        self.fare = float(fare)
        self.status = status
        self._booked_seats = set(booked_seats or ())

    @property
    def available_seats(self) -> int:
        return self.total_seats - len(self._booked_seats)

    def available_seat_numbers(self) -> list[int]:
        if self.status != "ACTIVE":
            return []
        all_seats = set(range(1, self.total_seats + 1))
        return sorted(all_seats - self._booked_seats)

    def reserve_seat(self, seat_number: int) -> None:
        if self.status != "ACTIVE":
            raise ValueError("Cannot book on a cancelled trip.")
        if not 1 <= seat_number <= self.total_seats:
            raise ValueError(f"Seat must be between 1 and {self.total_seats}.")
        if seat_number in self._booked_seats:
            raise ValueError(f"Seat {seat_number} is already booked.")
        self._booked_seats.add(seat_number)

    def release_seat(self, seat_number: int) -> None:
        self._booked_seats.discard(seat_number)

    def update_details(
            self,
            source=None,
            destination=None,
            travel_date=None,
            departure_time=None,
            total_seats=None,
            fare=None,
    ):

        if self.status != "ACTIVE":
            raise ValueError("Cannot update a cancelled trip.")
        if total_seats is not None:
            if self._booked_seats and total_seats < max(self._booked_seats):
                highest = max(self._booked_seats)
                raise ValueError(
                    f"Total seats cannot be less than highest booked seat ({highest})."
                )
            self.total_seats = total_seats
        if source is not None:
            self.source = source
        if destination is not None:
            self.destination = destination
        if travel_date is not None:
            self.travel_date = travel_date
        if departure_time is not None:
            self.departure_time = departure_time
        if fare is not None:
            self.fare = float(fare)

    def cancel(self) -> None:
        if self.status == "CANCELLED":
            raise ValueError("Trip is already cancelled.")
        self.status = "CANCELLED"

    def to_dict(self) -> dict:
        return {
            "trip_id": self.trip_id,
            "source": self.source,
            "destination": self.destination,
            "travel_date": self.travel_date,
            "departure_time": self.departure_time,
            "total_seats": self.total_seats,
            "available_seats": self.available_seats,
            "fare": self.fare,
            "status": self.status,
            "booked_seats": sorted(self._booked_seats),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Trip":
        return cls(
            trip_id=data["trip_id"],
            source=data["source"],
            destination=data["destination"],
            travel_date=data["travel_date"],
            departure_time=data["departure_time"],
            total_seats=int(data["total_seats"]),
            fare=float(data["fare"]),
            status=data.get("status", "ACTIVE"),
            booked_seats=data.get("booked_seats", []),
        )


class Passenger:
    def __init__(self, passenger_id: str, name: str, mobile: str, email: str):
        self.passenger_id = passenger_id
        self.name = name
        self.mobile = mobile
        self.email = email

    def to_dict(self) -> dict:
        return {
            "passenger_id": self.passenger_id,
            "name": self.name,
            "mobile": self.mobile,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Passenger":
        return cls(
            passenger_id=data["passenger_id"],
            name=data["name"],
            mobile=data["mobile"],
            email=data["email"],
        )


class Booking:
    def __init__(
        self,
        booking_id: str,
        passenger_id: str,
        trip_id: str,
        seat_number: int,
        booking_date: str,
        fare: float,
        status: str = "CONFIRMED",
    ):
        if status not in BOOKING_STATUSES:
            raise ValueError(f"Invalid booking status: {status}")

        self.booking_id = booking_id
        self.passenger_id = passenger_id
        self.trip_id = trip_id
        self.seat_number = int(seat_number)
        self.booking_date = booking_date
        self.fare = float(fare)
        self.status = status

    def cancel(self) -> None:
        if self.status == "CANCELLED":
            raise ValueError("Booking is already cancelled.")
        self.status = "CANCELLED"

    def to_dict(self) -> dict:
        return {
            "booking_id": self.booking_id,
            "passenger_id": self.passenger_id,
            "trip_id": self.trip_id,
            "seat_number": self.seat_number,
            "booking_date": self.booking_date,
            "fare": self.fare,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Booking":
        return cls(
            booking_id=data["booking_id"],
            passenger_id=data["passenger_id"],
            trip_id=data["trip_id"],
            seat_number=int(data["seat_number"]),
            booking_date=data["booking_date"],
            fare=float(data["fare"]),
            status=data.get("status", "CONFIRMED"),
        )
