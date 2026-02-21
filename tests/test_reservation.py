# REQ-3: Unit tests for Reservation class
"""Unit tests for Reservation class."""

import json
import unittest
import os
from unittest.mock import patch
from customer import Customer
from hotel import Hotel
from reservation import Reservation


class TestReservation(unittest.TestCase):
    """Test cases for Reservation class."""

    def setUp(self):
        """Set up test environment before each test."""
        self.test_reservation_file = "data/reservations.json"
        self.test_customer_file = "data/customers.json"
        self.test_hotel_file = "data/hotels.json"

        # Clean up any existing test data
        for file in [self.test_reservation_file, self.test_customer_file,
                     self.test_hotel_file]:
            if os.path.exists(file):
                os.remove(file)

        # Create test customer and hotel
        self.customer = Customer("C001", "Test Customer",
                                 "test@example.com", "555-0001")
        self.customer.create()

        self.hotel = Hotel("H001", "Test Hotel", "Test City", 10)
        self.hotel.create()

    def tearDown(self):
        """Clean up test environment after each test."""
        for file in [self.test_reservation_file, self.test_customer_file,
                     self.test_hotel_file]:
            if os.path.exists(file):
                os.remove(file)

    def test_create_reservation(self):
        """Test creating a new reservation."""
        reservation = Reservation("R001", "C001", "H001",
                                  "2024-01-01", "2024-01-05", "101")
        result = reservation.create()
        self.assertTrue(result)

        # Verify reservation was saved to file
        reservations = Reservation.load_all()
        self.assertIn("R001", reservations)
        self.assertEqual(reservations["R001"]["customer_id"], "C001")
        self.assertEqual(reservations["R001"]["hotel_id"], "H001")

    def test_cancel_reservation(self):
        """Test canceling a reservation."""
        reservation = Reservation("R002", "C001", "H001",
                                  "2024-02-01", "2024-02-05", "102")
        reservation.create()

        # Cancel the reservation
        result = reservation.cancel()
        self.assertTrue(result)

        # Verify reservation was removed
        reservations = Reservation.load_all()
        self.assertNotIn("R002", reservations)

    def test_load_from_file(self):
        """Test loading a reservation from file."""
        reservation = Reservation("R003", "C001", "H001",
                                  "2024-03-01", "2024-03-05", "103")
        reservation.create()

        # Load the reservation
        loaded = Reservation.load_from_file("R003")
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded.reservation_id, "R003")
        self.assertEqual(loaded.customer_id, "C001")
        self.assertEqual(loaded.hotel_id, "H001")
        self.assertEqual(loaded.check_in_date, "2024-03-01")
        self.assertEqual(loaded.check_out_date, "2024-03-05")
        self.assertEqual(loaded.room_number, "103")

    def test_load_all_reservations(self):
        """Test loading all reservations."""
        reservation1 = Reservation("R004", "C001", "H001",
                                   "2024-04-01", "2024-04-05", "104")
        reservation2 = Reservation("R005", "C001", "H001",
                                   "2024-05-01", "2024-05-05", "105")
        reservation1.create()
        reservation2.create()

        # Load all reservations
        reservations = Reservation.load_all()
        self.assertEqual(len(reservations), 2)
        self.assertIn("R004", reservations)
        self.assertIn("R005", reservations)

    def test_reservation_with_hotel_integration(self):
        """Test reservation integration with hotel room management."""
        # Create a hotel with limited rooms
        hotel = Hotel("H002", "Small Hotel", "Test Town", 5, 5)
        hotel.create()

        # Create a customer
        customer = Customer("C002", "Another Customer",
                            "another@example.com", "555-0002")
        customer.create()

        # Create reservation
        reservation = Reservation("R006", "C002", "H002",
                                  "2024-06-01", "2024-06-05", "201")
        result = reservation.create()
        self.assertTrue(result)

        # Reserve room in hotel
        hotel.reserve_room()

        # Verify room was reserved
        hotels = Hotel.load_all()
        self.assertEqual(hotels["H002"]["available_rooms"], 4)

    # Negative Test Cases

    def test_create_reservation_nonexistent_customer(self):
        """N4: Test creating reservation for non-existent customer."""
        reservation = Reservation("R100", "C999", "H001",
                                  "2024-07-01", "2024-07-05", "301")
        result = reservation.create()
        self.assertFalse(result)

    def test_create_reservation_nonexistent_hotel(self):
        """N4: Test creating reservation for non-existent hotel."""
        reservation = Reservation("R101", "C001", "H999",
                                  "2024-08-01", "2024-08-05", "302")
        result = reservation.create()
        self.assertFalse(result)

    def test_cancel_nonexistent_reservation(self):
        """N5: Test canceling a non-existent reservation."""
        reservation = Reservation("R999", "C001", "H001",
                                  "2024-09-01", "2024-09-05", "303")
        result = reservation.cancel()
        self.assertFalse(result)

    def test_load_corrupted_json_reservations(self):
        """N6: Test loading corrupted JSON file."""
        # Write corrupted JSON to file
        os.makedirs("data", exist_ok=True)
        with open(self.test_reservation_file, 'w', encoding='utf-8') as f:
            f.write("{ bad json data }")

        # Try to load - should return empty dict and print error
        reservations = Reservation.load_all()
        self.assertEqual(reservations, {})

    def test_create_reservation_with_invalid_data(self):
        """Test creating reservation with invalid data."""
        reservation1 = Reservation("", "C001", "H001",
                                   "2024-10-01", "2024-10-05", "304")
        result1 = reservation1.create()
        self.assertFalse(result1)

        reservation2 = Reservation("R102", "C001", "H001",
                                   None, "2024-10-05", "305")
        result2 = reservation2.create()
        self.assertFalse(result2)

    def test_create_duplicate_reservation(self):
        """Test creating a reservation with duplicate ID."""
        reservation1 = Reservation("R200", "C001", "H001",
                                   "2024-11-01", "2024-11-05", "401")
        reservation1.create()
        reservation2 = Reservation("R200", "C001", "H001",
                                   "2024-12-01", "2024-12-05", "402")
        result = reservation2.create()
        self.assertFalse(result)

    def test_load_nonexistent_reservation(self):
        """Test loading a reservation that doesn't exist."""
        loaded = Reservation.load_from_file("R888")
        self.assertIsNone(loaded)

    def test_load_from_file_key_error(self):
        """Test load_from_file handles malformed JSON records."""
        os.makedirs("data", exist_ok=True)
        with open(Reservation.DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({"R400": {"bad_field": "no data"}}, f)
        loaded = Reservation.load_from_file("R400")
        self.assertIsNone(loaded)

    def test_load_all_os_error(self):
        """Test load_all handles OSError when reading file."""
        Reservation("R306", "C001", "H001",
                    "2024-01-01", "2024-01-05", "101").create()
        with patch("builtins.open",
                   side_effect=OSError("permission denied")):
            reservations = Reservation.load_all()
        self.assertEqual(reservations, {})


if __name__ == '__main__':
    unittest.main()
