"""Optional interactive console menu for Hotel Reservation System."""

from customer import Customer
from hotel import Hotel
from reservation import Reservation


def display_main_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("    HOTEL RESERVATION SYSTEM")
    print("="*50)
    print("1. Manage Hotels")
    print("2. Manage Customers")
    print("3. Manage Reservations")
    print("4. Exit")
    print("="*50)


def manage_hotels():
    """Handle hotel management operations."""
    while True:
        print("\n--- Hotel Management ---")
        print("1. Create Hotel")
        print("2. View All Hotels")
        print("3. Modify Hotel")
        print("4. Delete Hotel")
        print("5. Reserve Room")
        print("6. Cancel Room Reservation")
        print("7. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            hotel_id = input("Enter Hotel ID: ").strip()
            name = input("Enter Hotel Name: ").strip()
            location = input("Enter Location: ").strip()
            try:
                total_rooms = int(input("Enter Total Rooms: ").strip())
                hotel = Hotel(hotel_id, name, location, total_rooms)
                if hotel.create():
                    print("Hotel created successfully!")
            except ValueError:
                print("Error: Total rooms must be a number")

        elif choice == "2":
            hotels = Hotel.load_all()
            if hotels:
                print("\nAll Hotels:")
                for hotel_data in hotels.values():
                    hotel = Hotel(
                        hotel_data["hotel_id"],
                        hotel_data["name"],
                        hotel_data["location"],
                        hotel_data["total_rooms"],
                        hotel_data["available_rooms"]
                    )
                    hotel.display()
            else:
                print("No hotels found.")

        elif choice == "3":
            hotel_id = input("Enter Hotel ID to modify: ").strip()
            hotel = Hotel.load_from_file(hotel_id)
            if hotel:
                name = input("Enter new name (or Enter to skip): ")
                location = input("Enter new location (or Enter to skip): ")
                total_rooms_str = input(
                    "Enter new total rooms (or Enter to skip): "
                )

                kwargs = {}
                if name.strip():
                    kwargs['name'] = name.strip()
                if location.strip():
                    kwargs['location'] = location.strip()
                if total_rooms_str.strip():
                    try:
                        kwargs['total_rooms'] = int(total_rooms_str.strip())
                    except ValueError:
                        print("Invalid number for total rooms")
                        continue

                if hotel.modify(**kwargs):
                    print("Hotel modified successfully!")

        elif choice == "4":
            hotel_id = input("Enter Hotel ID to delete: ").strip()
            hotel = Hotel.load_from_file(hotel_id)
            if hotel and hotel.delete():
                print("Hotel deleted successfully!")

        elif choice == "5":
            hotel_id = input("Enter Hotel ID: ").strip()
            hotel = Hotel.load_from_file(hotel_id)
            if hotel and hotel.reserve_room():
                print("Room reserved successfully!")

        elif choice == "6":
            hotel_id = input("Enter Hotel ID: ").strip()
            hotel = Hotel.load_from_file(hotel_id)
            if hotel and hotel.cancel_reservation():
                print("Reservation canceled successfully!")

        elif choice == "7":
            break
        else:
            print("Invalid choice. Please try again.")


def manage_customers():
    """Handle customer management operations."""
    while True:
        print("\n--- Customer Management ---")
        print("1. Create Customer")
        print("2. View All Customers")
        print("3. Modify Customer")
        print("4. Delete Customer")
        print("5. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            customer_id = input("Enter Customer ID: ").strip()
            name = input("Enter Customer Name: ").strip()
            email = input("Enter Email: ").strip()
            phone = input("Enter Phone: ").strip()
            customer = Customer(customer_id, name, email, phone)
            if customer.create():
                print("Customer created successfully!")

        elif choice == "2":
            customers = Customer.load_all()
            if customers:
                print("\nAll Customers:")
                for customer_data in customers.values():
                    customer = Customer(
                        customer_data["customer_id"],
                        customer_data["name"],
                        customer_data["email"],
                        customer_data["phone"]
                    )
                    customer.display()
            else:
                print("No customers found.")

        elif choice == "3":
            customer_id = input("Enter Customer ID to modify: ").strip()
            customer = Customer.load_from_file(customer_id)
            if customer:
                name = input("Enter new name (or press Enter to skip): ")
                email = input("Enter new email (or press Enter to skip): ")
                phone = input("Enter new phone (or press Enter to skip): ")

                kwargs = {}
                if name.strip():
                    kwargs['name'] = name.strip()
                if email.strip():
                    kwargs['email'] = email.strip()
                if phone.strip():
                    kwargs['phone'] = phone.strip()

                if customer.modify(**kwargs):
                    print("Customer modified successfully!")

        elif choice == "4":
            customer_id = input("Enter Customer ID to delete: ").strip()
            customer = Customer.load_from_file(customer_id)
            if customer and customer.delete():
                print("Customer deleted successfully!")

        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")


def manage_reservations():
    """Handle reservation management operations."""
    while True:
        print("\n--- Reservation Management ---")
        print("1. Create Reservation")
        print("2. View All Reservations")
        print("3. Cancel Reservation")
        print("4. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            reservation_id = input("Enter Reservation ID: ").strip()
            customer_id = input("Enter Customer ID: ").strip()
            hotel_id = input("Enter Hotel ID: ").strip()
            check_in = input("Enter Check-in Date (YYYY-MM-DD): ").strip()
            check_out = input("Enter Check-out Date (YYYY-MM-DD): ").strip()
            room_number = input("Enter Room Number: ").strip()

            reservation = Reservation(
                reservation_id, customer_id, hotel_id,
                check_in, check_out, room_number
            )
            if reservation.create():
                print("Reservation created successfully!")
                # Also reserve room in hotel
                hotel = Hotel.load_from_file(hotel_id)
                if hotel:
                    hotel.reserve_room()

        elif choice == "2":
            reservations = Reservation.load_all()
            if reservations:
                print("\nAll Reservations:")
                for res_id, res_data in reservations.items():
                    print(f"\nReservation ID: {res_id}")
                    print(f"Customer ID: {res_data['customer_id']}")
                    print(f"Hotel ID: {res_data['hotel_id']}")
                    print(f"Check-in: {res_data['check_in_date']}")
                    print(f"Check-out: {res_data['check_out_date']}")
                    print(f"Room Number: {res_data['room_number']}")
            else:
                print("No reservations found.")

        elif choice == "3":
            reservation_id = input("Enter Reservation ID to cancel: ").strip()
            reservation = Reservation.load_from_file(reservation_id)
            if reservation:
                hotel_id = reservation.hotel_id
                if reservation.cancel():
                    print("Reservation canceled successfully!")
                    # Also free up room in hotel
                    hotel = Hotel.load_from_file(hotel_id)
                    if hotel:
                        hotel.cancel_reservation()

        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    """Main entry point for the application."""
    print("\nWelcome to the Hotel Reservation System!")

    while True:
        display_main_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            manage_hotels()
        elif choice == "2":
            manage_customers()
        elif choice == "3":
            manage_reservations()
        elif choice == "4":
            print("\nThank you for using Hotel Reservation System!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
