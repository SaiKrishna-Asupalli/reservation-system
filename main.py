from service import ReservationService


def prompt_optional(label):
    raw = input(f"{label} (Enter to keep): ").strip()
    return raw if raw else None


def show_trip(trip):
    print(
        f"{trip.trip_id} | {trip.source} -> {trip.destination} | "
        f"{trip.travel_date} {trip.departure_time} | "
        f"Seats: {trip.available_seats}/{trip.total_seats} | "
        f"Fare: ₹{trip.fare:.2f} | {trip.status}"
    )


def show_passenger(passenger):
    print(
        f"{passenger.passenger_id} | {passenger.name} | "
        f"{passenger.mobile} | {passenger.email}"
    )


def show_booking(booking):
    print(
        f"{booking.booking_id} | Passenger: {booking.passenger_id} | "
        f"Trip: {booking.trip_id} | Seat: {booking.seat_number} | "
        f"Date: {booking.booking_date} | Fare: ₹{booking.fare:.2f} | "
        f"{booking.status}"
    )


def trips_menu(service):
    while True:
        print("\n--- Trips ---")
        print("1. Add trip")
        print("2. View trips")
        print("3. Search trips")
        print("4. Update trip")
        print("5. Cancel trip")
        print("0. Back")
        choice = input("Choice: ").strip()

        try:
            if choice == "1":
                trip = service.add_trip(
                    input("Trip ID (TR-101): "),
                    input("Source: "),
                    input("Destination: "),
                    input("Travel date (YYYY-MM-DD): "),
                    input("Departure time (HH:MM): "),
                    input("Total seats: "),
                    input("Fare: "),
                )
                print(f"Added {trip.trip_id}.")
            elif choice == "2":
                trips = service.view_trips()
                if not trips:
                    print("No trips found.")
                for trip in trips:
                    show_trip(trip)
            elif choice == "3":
                trips = service.search_trips(
                    input("Source (Enter to skip): "),
                    input("Destination (Enter to skip): "),
                    input("Date YYYY-MM-DD (Enter to skip): "),
                )
                if not trips:
                    print("No matching trips.")
                for trip in trips:
                    show_trip(trip)
            elif choice == "4":
                trip = service.update_trip(
                    input("Trip ID (TR-101): "),
                    source=prompt_optional("Source"),
                    destination=prompt_optional("Destination"),
                    travel_date=prompt_optional("Travel date YYYY-MM-DD"),
                    departure_time=prompt_optional("Departure time HH:MM"),
                    total_seats=prompt_optional("Total seats"),
                    fare=prompt_optional("Fare"),
                )
                print(f"Updated {trip.trip_id}.")
            elif choice == "5":
                cancelled = service.cancel_trip(input("Trip ID (TR-101): "))
                print(f"Trip cancelled. Auto-cancelled bookings: {cancelled}.")
            elif choice == "0":
                return
            else:
                print("Invalid option.")
        except ValueError as err:
            print(f"Error: {err}")


def passengers_menu(service):
    while True:
        print("\n--- Passengers ---")
        print("1. Register passenger")
        print("2. View passengers")
        print("3. Search passengers")
        print("0. Back")
        choice = input("Choice: ").strip()

        try:
            if choice == "1":
                passenger = service.register_passenger(
                    input("Passenger ID (PS-101): "),
                    input("Name: "),
                    input("Mobile (10 digits): "),
                    input("Email: "),
                )
                print(f"Registered {passenger.passenger_id}.")
            elif choice == "2":
                passengers = service.view_passengers()
                if not passengers:
                    print("No passengers found.")
                for passenger in passengers:
                    show_passenger(passenger)
            elif choice == "3":
                passengers = service.search_passengers(input("Search text: "))
                if not passengers:
                    print("No matching passengers.")
                for passenger in passengers:
                    show_passenger(passenger)
            elif choice == "0":
                return
            else:
                print("Invalid option.")
        except ValueError as err:
            print(f"Error: {err}")


def bookings_menu(service):
    while True:
        print("\n--- Reservations ---")
        print("1. Book ticket")
        print("2. View booking")
        print("3. Cancel booking")
        print("4. View passenger bookings")
        print("5. Check available seats")
        print("0. Back")
        choice = input("Choice: ").strip()

        try:
            if choice == "1":
                booking = service.book_ticket(
                    input("Booking ID (BK-101): "),
                    input("Passenger ID (PS-101): "),
                    input("Trip ID (TR-101): "),
                    input("Seat number: "),
                )
                print(f"Booked {booking.booking_id} (Seat {booking.seat_number}).")
            elif choice == "2":
                show_booking(service.view_booking(input("Booking ID (BK-101): ")))
            elif choice == "3":
                booking = service.cancel_booking(input("Booking ID (BK-101): "))
                print(f"Cancelled {booking.booking_id}. Seat {booking.seat_number} released.")
            elif choice == "4":
                bookings = service.view_passenger_bookings(
                    input("Passenger ID (PS-101): ")
                )
                if not bookings:
                    print("No bookings for this passenger.")
                for booking in bookings:
                    show_booking(booking)
            elif choice == "5":
                seats = service.check_available_seats(input("Trip ID (TR-101): "))
                print("Available seats:", seats if seats else "None")
            elif choice == "0":
                return
            else:
                print("Invalid option.")
        except ValueError as err:
            print(f"Error: {err}")


def reports_menu(service):
    while True:
        print("\n--- Reports ---")
        print("1. Available seats")
        print("2. Trip bookings")
        print("3. Passenger booking history")
        print("4. Cancelled bookings")
        print("5. Revenue")
        print("0. Back")
        choice = input("Choice: ").strip()

        try:
            if choice == "1":
                rows = service.report_available_seats()
                if not rows:
                    print("No trips found.")
                for row in rows:
                    print(
                        f"{row['trip_id']} | {row['route']} | {row['travel_date']} | "
                        f"{row['status']} | Free ({row['available_count']}): {row['available_seats']}"
                    )
            elif choice == "2":
                bookings = service.report_trip_bookings(input("Trip ID (TR-101): "))
                if not bookings:
                    print("No bookings for this trip.")
                for booking in bookings:
                    show_booking(booking)
            elif choice == "3":
                bookings = service.report_passenger_history(
                    input("Passenger ID (PS-101): ")
                )
                if not bookings:
                    print("No bookings for this passenger.")
                for booking in bookings:
                    show_booking(booking)
            elif choice == "4":
                bookings = service.report_cancelled_bookings()
                if not bookings:
                    print("No cancelled bookings.")
                for booking in bookings:
                    show_booking(booking)
            elif choice == "5":
                summary = service.report_revenue()
                print(
                    f"Confirmed bookings: {summary['confirmed_count']} | "
                    f"Revenue: ₹{summary['total_revenue']:.2f}"
                )
            elif choice == "0":
                return
            else:
                print("Invalid option.")
        except ValueError as err:
            print(f"Error: {err}")


def main():
    try:
        service = ReservationService()
    except ValueError as err:
        print(f"Startup error: {err}")
        return

    while True:
        print("\n=== Bus / Train Reservation System ===")
        print("1. Trips")
        print("2. Passengers")
        print("3. Reservations")
        print("4. Reports")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            trips_menu(service)
        elif choice == "2":
            passengers_menu(service)
        elif choice == "3":
            bookings_menu(service)
        elif choice == "4":
            reports_menu(service)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
