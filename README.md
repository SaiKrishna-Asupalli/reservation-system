# Bus & Train Ticket Reservation System

A console-based **Bus & Train Ticket Reservation System** built in Python using a clean, 5-layer architecture (`models.py`, `validators.py`, `storage.py`, `service.py`, and `main.py`). The application manages scheduled trips, passenger registrations, single-seat ticket bookings, cancellations, and summary revenue reports with crash-safe local JSON persistence and zero external dependencies.

---

## Key Features

* **Trip Management:** Add new trips, view all scheduled trips, search/filter by source, destination, or travel date, update active trip details, and cancel trips.
* **Passenger Management:** Register new passengers, view all registered passengers, and search passengers by ID or name.
* **Ticket Reservations:** Check live available seat numbers, book specific seats, view individual or passenger-wide bookings, and cancel tickets with automatic seat release.
* **Cascading Trip Cancellation:** Cancelling an active trip automatically cancels all `CONFIRMED` bookings linked to that trip and releases their seats.
* **Summary Reports:** View available seats across all trips, trip-wise bookings, passenger booking histories, cancelled bookings, and total revenue (calculated strictly from `CONFIRMED` bookings).
* **Strict Input & Rule Validation:** Normalizes IDs to uppercase (`TR-101`, `PS-101`, `BK-101`), validates 10-digit Indian mobile numbers (`6–9`), checks email formats, enforces `YYYY-MM-DD` dates and 24-hour `HH:MM` times, and prevents double-booking or modifying cancelled records.
* **Crash-Safe JSON Storage:** Saves records to `data/trips.json`, `data/passengers.json`, and `data/bookings.json` using atomic `.tmp` file writes and `os.replace()` to prevent data corruption.

---

## Tech Stack

* **Language:** Python 3.9+
* **Libraries Used:** Python Standard Library only (`json`, `os`, `datetime`, `re`, `pathlib`, `math`)
* **Storage:** Local JSON files

---

## Project Structure

```text
reservation_system/
│
├── main.py                # Entry point: interactive console menus and error display
├── service.py             # Business logic, in-memory ID maps, workflows, and reports
├── storage.py             # Crash-safe JSON reading and atomic file writing
├── validators.py          # Input format, regex, date/time, and positive-number checks
├── models.py              # OOP data models (Trip, Passenger, Booking)
├── README.md              # Project documentation
│
└── data/                  # Auto-created directory for persistent records
    ├── trips.json
    ├── passengers.json
    └── bookings.json
```

---

## System Architecture

The application follows a **layered separation of concerns** where each module has a single responsibility:

1. **`models.py` (Data Layer):** Defines `Trip`, `Passenger`, and `Booking` classes with encapsulation (`_booked_seats`), computed properties (`available_seats`), state validation (`__init__`), and JSON serialization helpers (`to_dict()` / `from_dict()`).
2. **`validators.py` (Validation Layer):** Stateless utility functions using regular expressions (`re`) and `datetime.strptime()` to sanitize and validate all user inputs before processing.
3. **`storage.py` (Persistence Layer):** Handles loading and saving records to `data/*.json` using UTF-8 context managers (`with open`) and atomic `.tmp` + `os.replace()` writes.
4. **`service.py` (Business Logic Layer):** Acts as the central coordinator using in-memory dictionaries (`trips_by_id`, `passengers_by_id`, `bookings_by_id`) for fast O(1) lookups, guard checks, cascading cancellations, and report generation.
5. **`main.py` (Presentation Layer):** Runs the interactive CLI menu loops and wraps service calls in `try-except` blocks to display clear, user-friendly error messages.

---

## Getting Started

### Prerequisites
* Python **3.9** or higher installed on your system.
* No `pip install` or third-party packages required.

### Installation & Running
1. Clone or download the project folder:
   ```bash
   git clone https://github.com<your-username>/<your-repo-name>.git
   cd reservation_system
   ```
2. Run the application from your terminal or Command Prompt:
   ```bash
   python main.py
   ```

---

## Menu Guide & Usage

When you run `python main.py`, the main menu provides four core modules:

```text
=== Bus / Train Ticket Reservation System ===
1. Trips
2. Passengers
3. Reservations
4. Reports
0. Exit
```

### 1. Trips Menu
* **1. Add trip:** Create a new trip with ID (`TR-101`), source, destination, travel date (`YYYY-MM-DD`), departure time (`HH:MM`), total seats, and fare.
* **2. View trips:** List all trips with route, schedule, `available/total` seats, fare (`₹`), and status (`ACTIVE` or `CANCELLED`).
* **3. Search trips:** Filter trips by source, destination, or date (press `Enter` to skip any filter).
* **4. Update trip:** Modify route, date, time, total seats, or fare for an `ACTIVE` trip.
* **5. Cancel trip:** Mark an `ACTIVE` trip as `CANCELLED` and automatically cancel all its `CONFIRMED` bookings.

### 2. Passengers Menu
* **1. Register passenger:** Add a passenger with ID (`PS-101`), full name, 10-digit mobile number, and email.
* **2. View passengers:** Display all registered passengers.
* **3. Search passengers:** Look up passengers by ID or partial name.

### 3. Reservations Menu
* **1. Book ticket:** Reserve a single seat on an `ACTIVE` trip (`BK-101`) for a registered passenger.
* **2. View booking:** Look up full ticket details by Booking ID.
* **3. Cancel booking:** Mark a booking as `CANCELLED` and free the reserved seat on the trip.
* **4. View passenger bookings:** List all bookings belonging to a specific passenger.
* **5. Check available seats:** Display all currently unbooked seat numbers for a trip.

### 4. Reports Menu
* **1. Available seats:** Summary of free seats across all trips.
* **2. Trip bookings:** List all bookings associated with a specific Trip ID.
* **3. Passenger bookings:** Full booking history for a Passenger ID.
* **4. Cancelled bookings:** View all cancelled reservations across the system.
* **5. Revenue:** Calculate total confirmed booking count and total revenue earned (`₹`).

---

## Validation & Business Rules

| Field / Rule | Requirement |
| :--- | :--- |
| **IDs** | Automatically trimmed and normalized to uppercase (e.g., `tr-101` → `TR-101`). Duplicate IDs are rejected. |
| **Mobile Number** | Must be exactly 10 digits starting with `6`, `7`, `8`, or `9`. |
| **Email** | Must match standard `username@domain.ext` format. |
| **Travel Date** | Must be a valid calendar date in `YYYY-MM-DD` format. |
| **Departure Time** | Must be a valid 24-hour clock time in `HH:MM` format. |
| **Seats & Fare** | Total seats and seat numbers must be positive integers; fare must be a finite positive number. |
| **Cancelled Trips** | Cannot be updated, re-cancelled, or booked. |
| **Seat Reduction** | When updating a trip, `total_seats` cannot be reduced below the highest currently booked seat number. |

---

## Project Links

* **Presentation (PPT):** `https://docs.google.com/presentation/d/1dDMZivJ_CSsQaGlNFcl-MlUtZPVOrn6v/edit?usp=sharing&ouid=105369033989615099887&rtpof=true&sd=true`
* **Video Walkthrough:** `https://youtu.be/mk2olBLOnMg?si=ELuEZP98xOYM2KzI`
