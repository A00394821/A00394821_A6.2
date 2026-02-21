# REQ-1: Hotel abstraction
"""Hotel class for Hotel Reservation System."""

import json
import os


class Hotel:
    """Represents a hotel in the reservation system."""

    DATA_FILE = "data/hotels.json"

    # pylint: disable=too-many-arguments,too-many-positional-arguments
    def __init__(self, hotel_id, name, location, total_rooms,
                 available_rooms=None):
        """
        Initialize a Hotel object.

        Args:
            hotel_id (str): Unique hotel identifier
            name (str): Hotel name
            location (str): Hotel location
            total_rooms (int): Total number of rooms
            available_rooms (int, optional): Available rooms
        """
        self.hotel_id = hotel_id
        self.name = name
        self.location = location
        self.total_rooms = total_rooms
        self.available_rooms = (available_rooms if available_rooms is not None
                                else total_rooms)

    # REQ-5: Validate input data; errors printed, execution continues
    def _validate(self):  # pylint: disable=too-many-return-statements
        """
        Validate hotel data.

        Returns:
            bool: True if valid, False otherwise
        """
        if not self.hotel_id or not isinstance(self.hotel_id, str):
            print("Error: hotel_id must be a non-empty string")
            return False
        if not self.name or not isinstance(self.name, str):
            print("Error: name must be a non-empty string")
            return False
        if not self.location or not isinstance(self.location, str):
            print("Error: location must be a non-empty string")
            return False
        if not isinstance(self.total_rooms, int) or self.total_rooms <= 0:
            print("Error: total_rooms must be a positive integer")
            return False
        if not isinstance(self.available_rooms, int):
            print("Error: available_rooms must be an integer")
            return False
        if self.available_rooms < 0 or self.available_rooms > self.total_rooms:
            print("Error: available_rooms must be between 0 and total_rooms")
            return False
        return True

    def create(self):  # REQ-2: Create Hotel
        """
        Create and save a new hotel to the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        if not self._validate():
            return False

        try:
            hotels = self.load_all()
            if self.hotel_id in hotels:
                print(f"Error: Hotel {self.hotel_id} already exists")
                return False

            hotels[self.hotel_id] = {
                "hotel_id": self.hotel_id,
                "name": self.name,
                "location": self.location,
                "total_rooms": self.total_rooms,
                "available_rooms": self.available_rooms
            }
            self.save_to_file(hotels)
            return True
        except OSError as e:
            print(f"Error creating hotel: {e}")
            return False

    def delete(self):  # REQ-2: Delete Hotel
        """
        Delete the hotel from the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            hotels = self.load_all()
            if self.hotel_id in hotels:
                del hotels[self.hotel_id]
                self.save_to_file(hotels)
                return True
            print(f"Hotel {self.hotel_id} not found")
            return False
        except OSError as e:
            print(f"Error deleting hotel: {e}")
            return False

    def display(self):  # REQ-2: Display Hotel
        """Display hotel information."""
        print(f"\nHotel ID: {self.hotel_id}")
        print(f"Name: {self.name}")
        print(f"Location: {self.location}")
        print(f"Total Rooms: {self.total_rooms}")
        print(f"Available Rooms: {self.available_rooms}")

    def modify(self, name=None, location=None,  # REQ-2: Modify Hotel
               total_rooms=None):
        """
        Modify hotel information.

        Args:
            name (str, optional): New hotel name
            location (str, optional): New location
            total_rooms (int, optional): New total rooms

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            hotels = self.load_all()
            if self.hotel_id not in hotels:
                print(f"Hotel {self.hotel_id} not found")
                return False

            if name is not None:
                self.name = name
                hotels[self.hotel_id]["name"] = name
            if location is not None:
                self.location = location
                hotels[self.hotel_id]["location"] = location
            if total_rooms is not None:
                self.total_rooms = total_rooms
                hotels[self.hotel_id]["total_rooms"] = total_rooms

            self.save_to_file(hotels)
            return True
        except OSError as e:
            print(f"Error modifying hotel: {e}")
            return False

    def reserve_room(self):  # REQ-2: Reserve a Room
        """
        Reserve a room in the hotel (decrease available rooms).

        Returns:
            bool: True if successful, False if no rooms available
        """
        try:
            hotels = self.load_all()
            if self.hotel_id not in hotels:
                print(f"Hotel {self.hotel_id} not found")
                return False

            if hotels[self.hotel_id]["available_rooms"] <= 0:
                print(f"No available rooms in hotel {self.hotel_id}")
                return False

            self.available_rooms -= 1
            hotels[self.hotel_id]["available_rooms"] = self.available_rooms
            self.save_to_file(hotels)
            return True
        except OSError as e:
            print(f"Error reserving room: {e}")
            return False

    def cancel_reservation(self):  # REQ-2: Cancel Reservation
        """
        Cancel a reservation (increase available rooms).

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            hotels = self.load_all()
            if self.hotel_id not in hotels:
                print(f"Hotel {self.hotel_id} not found")
                return False

            if self.available_rooms >= self.total_rooms:
                print(f"All rooms already available in hotel {self.hotel_id}")
                return False

            self.available_rooms += 1
            hotels[self.hotel_id]["available_rooms"] = self.available_rooms
            self.save_to_file(hotels)
            return True
        except OSError as e:
            print(f"Error canceling reservation: {e}")
            return False

    @staticmethod
    def save_to_file(hotels):
        """
        Save hotels dictionary to JSON file.

        Args:
            hotels (dict): Dictionary of hotels to save
        """
        os.makedirs(os.path.dirname(Hotel.DATA_FILE), exist_ok=True)
        with open(Hotel.DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(hotels, f, indent=2)

    @staticmethod
    def load_from_file(hotel_id):
        """
        Load a specific hotel from the data file.

        Args:
            hotel_id (str): Hotel ID to load

        Returns:
            Hotel: Hotel object if found, None otherwise
        """
        try:
            hotels = Hotel.load_all()
            if hotel_id in hotels:
                data = hotels[hotel_id]
                return Hotel(
                    data["hotel_id"],
                    data["name"],
                    data["location"],
                    data["total_rooms"],
                    data["available_rooms"]
                )
            print(f"Hotel {hotel_id} not found")
            return None
        except (KeyError, OSError) as e:
            print(f"Error loading hotel: {e}")
            return None

    @staticmethod
    def load_all():
        """
        Load all hotels from the data file.

        Returns:
            dict: Dictionary of all hotels (empty dict if file not found)
        """
        try:
            if os.path.exists(Hotel.DATA_FILE):
                with open(Hotel.DATA_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except json.JSONDecodeError as e:  # REQ-5: corrupted file
            print(f"Error decoding JSON file: {e}")
            return {}
        except OSError as e:  # REQ-5: file I/O error
            print(f"Error loading hotels: {e}")
            return {}
