# REQ-1: Reservation abstraction
"""Reservation class for Hotel Reservation System."""

import json
import os
from customer import Customer
from hotel import Hotel


class Reservation:
    """Represents a reservation in the hotel reservation system."""

    DATA_FILE = "data/reservations.json"

    # pylint: disable=too-many-arguments,too-many-positional-arguments
    def __init__(self, reservation_id, customer_id, hotel_id,
                 check_in_date, check_out_date, room_number):
        """
        Initialize a Reservation object.

        Args:
            reservation_id (str): Unique reservation identifier
            customer_id (str): Customer ID making the reservation
            hotel_id (str): Hotel ID for the reservation
            check_in_date (str): Check-in date
            check_out_date (str): Check-out date
            room_number (str): Assigned room number
        """
        self.reservation_id = reservation_id
        self.customer_id = customer_id
        self.hotel_id = hotel_id
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.room_number = room_number

    # REQ-5: Validate input data; errors printed, execution continues
    def _validate(self):  # pylint: disable=too-many-return-statements
        """
        Validate reservation data including foreign key constraints.

        Returns:
            bool: True if valid, False otherwise
        """
        if not self.reservation_id or not isinstance(self.reservation_id, str):
            print("Error: reservation_id must be a non-empty string")
            return False
        if not self.customer_id or not isinstance(self.customer_id, str):
            print("Error: customer_id must be a non-empty string")
            return False
        if not self.hotel_id or not isinstance(self.hotel_id, str):
            print("Error: hotel_id must be a non-empty string")
            return False
        if not self.check_in_date or not isinstance(self.check_in_date, str):
            print("Error: check_in_date must be a non-empty string")
            return False
        if not self.check_out_date or not isinstance(self.check_out_date, str):
            print("Error: check_out_date must be a non-empty string")
            return False
        if not self.room_number or not isinstance(self.room_number, str):
            print("Error: room_number must be a non-empty string")
            return False

        # Validate foreign keys
        customers = Customer.load_all()
        if self.customer_id not in customers:
            print(f"Error: Customer {self.customer_id} does not exist")
            return False

        hotels = Hotel.load_all()
        if self.hotel_id not in hotels:
            print(f"Error: Hotel {self.hotel_id} does not exist")
            return False

        return True

    def create(self):  # REQ-2: Create Reservation
        """
        Create and save a new reservation to the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        if not self._validate():
            return False

        try:
            reservations = self.load_all()
            if self.reservation_id in reservations:
                print(f"Error: Reservation {self.reservation_id} "
                      f"already exists")
                return False

            reservations[self.reservation_id] = {
                "reservation_id": self.reservation_id,
                "customer_id": self.customer_id,
                "hotel_id": self.hotel_id,
                "check_in_date": self.check_in_date,
                "check_out_date": self.check_out_date,
                "room_number": self.room_number
            }
            self.save_to_file(reservations)
            return True
        except OSError as e:
            print(f"Error creating reservation: {e}")
            return False

    def cancel(self):  # REQ-2: Cancel Reservation
        """
        Cancel (delete) the reservation from the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            reservations = self.load_all()
            if self.reservation_id in reservations:
                del reservations[self.reservation_id]
                self.save_to_file(reservations)
                return True
            print(f"Reservation {self.reservation_id} not found")
            return False
        except OSError as e:
            print(f"Error canceling reservation: {e}")
            return False

    @staticmethod
    def save_to_file(reservations):
        """
        Save reservations dictionary to JSON file.

        Args:
            reservations (dict): Dictionary of reservations to save
        """
        os.makedirs(os.path.dirname(Reservation.DATA_FILE), exist_ok=True)
        with open(Reservation.DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(reservations, f, indent=2)

    @staticmethod
    def load_from_file(reservation_id):
        """
        Load a specific reservation from the data file.

        Args:
            reservation_id (str): Reservation ID to load

        Returns:
            Reservation: Reservation object if found, None otherwise
        """
        try:
            reservations = Reservation.load_all()
            if reservation_id in reservations:
                data = reservations[reservation_id]
                return Reservation(
                    data["reservation_id"],
                    data["customer_id"],
                    data["hotel_id"],
                    data["check_in_date"],
                    data["check_out_date"],
                    data["room_number"]
                )
            print(f"Reservation {reservation_id} not found")
            return None
        except (KeyError, OSError) as e:
            print(f"Error loading reservation: {e}")
            return None

    @staticmethod
    def load_all():
        """
        Load all reservations from the data file.

        Returns:
            dict: Dictionary of all reservations (empty if file not found)
        """
        try:
            if os.path.exists(Reservation.DATA_FILE):
                with open(Reservation.DATA_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except json.JSONDecodeError as e:  # REQ-5: corrupted file
            print(f"Error decoding JSON file: {e}")
            return {}
        except OSError as e:  # REQ-5: file I/O error
            print(f"Error loading reservations: {e}")
            return {}
