import json
import os
from pathlib import Path

from models import Booking, Passenger, Trip

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_records(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Corrupted data file: {filename}") from exc
    if not isinstance(data, list):
        raise ValueError(f"Expected a list in {filename}.")
    return data


def save_records(filename, records):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / filename
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    os.replace(tmp_path, path)


def load_all():
    trips = {}
    for item in load_records("trips.json"):
        trip = Trip.from_dict(item)
        trips[trip.trip_id] = trip

    passengers = {}
    for item in load_records("passengers.json"):
        passenger = Passenger.from_dict(item)
        passengers[passenger.passenger_id] = passenger

    bookings = {}
    for item in load_records("bookings.json"):
        booking = Booking.from_dict(item)
        bookings[booking.booking_id] = booking

    return trips, passengers, bookings


def save_all(trips, passengers, bookings):
    save_records("trips.json", [t.to_dict() for t in trips.values()])
    save_records("passengers.json", [p.to_dict() for p in passengers.values()])
    save_records("bookings.json", [b.to_dict() for b in bookings.values()])
