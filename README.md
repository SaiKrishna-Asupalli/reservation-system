# Bus / Train Ticket Reservation System

Console-based Python application for managing scheduled trips, passengers, single-seat reservations, cancellations, and summary reports with JSON persistence.

## Features

- **Trips:** add, view, search (source, destination, date), update, and cancel trips.
- **Passengers:** register, view, and search by ID, name, mobile, or email.
- **Reservations:** book one seat per booking, view booking, cancel booking, view passenger bookings, and check available seat numbers.
- **Reports:** available seats, trip bookings, passenger booking history, cancelled bookings, and revenue.

## Tech Stack

- **Language:** Python 3.9+ (tested on Python 3.9.10)
- **Libraries:** Python standard library only (`datetime`, `json`, `math`, `os`, `pathlib`, `re`)
- **Storage:** Local JSON files

## Project Structure

```text
reservation_system/
├── main.py          # Console menus, prompts, and error display
├── service.py       # In-memory ID maps, workflows, and reports
├── models.py        # Trip, Passenger, and Booking classes
├── validators.py    # Input format and positive-number validation
├── storage.py       # Atomic JSON load/save helpers
└── data/            # Created automatically on save
```

## Setup and Run

No external packages or virtual environment packages are required.

```bash
git clone <your-public-repo-url>
cd reservation_system
python main.py
```

## Environment Variables

None. This application runs locally with no API keys, database credentials, or `.env` file.

## Data Storage Notes

No API or SQL database is used. Records are stored in `data/` (created automatically when saving):

- `data/trips.json`
- `data/passengers.json`
- `data/bookings.json`

Each file holds a JSON list of objects. Writes go to a `.tmp` file first and swap in via `os.replace()`. Missing or blank files start empty; invalid JSON raises a startup error instead of overwriting data.

```json
{
  "trip_id": "TR-101",
  "source": "Hyderabad",
  "destination": "Bengaluru",
  "travel_date": "2026-12-20",
  "departure_time": "21:00",
  "total_seats": 10,
  "available_seats": 9,
  "fare": 800.0,
  "status": "ACTIVE",
  "booked_seats": [4]
}
```

## Business Rules and Validation

- **IDs:** normalized to uppercase (`TR-101`, `PS-101`, `BK-101`); duplicate IDs are rejected.
- **Contact & schedule:** 10-digit Indian mobile (`6`–`9` start), basic email check, `YYYY-MM-DD` date, and 24-hour `HH:MM` time.
- **Seats:** `available_seats` is derived from `total_seats - len(_booked_seats)`. Duplicate active seats and bookings on cancelled trips are blocked.
- **Trip updates:** `total_seats` cannot be reduced below the highest currently booked seat number.
- **Cancellations:** cancelling a booking frees its seat; double-cancellation is rejected. Cancelling a trip auto-cancels its `CONFIRMED` bookings and releases their seats.
- **Fare & revenue:** each booking stores a copy of `trip.fare` at booking time; revenue sums `CONFIRMED` bookings only.

## Team Member Contributions

Individual project by **<Your Name>** — designed and implemented `validators.py`, `models.py`, `storage.py`, `service.py`, `main.py`, manual test cases, and documentation.
