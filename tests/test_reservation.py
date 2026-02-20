"""Unit tests for Reservation class."""

import unittest
import os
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

        for file in [self.test_reservation_file, self.test_customer_file,
                     self.test_hotel_file]:
            if os.path.exists(file):
                os.remove(file)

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

        reservations = Reservation.load_all()
        self.assertIn("R001", reservations)
        self.assertEqual(reservations["R001"]["customer_id"], "C001")
        self.assertEqual(reservations["R001"]["hotel_id"], "H001")

    def test_cancel_reservation(self):
        """Test canceling a reservation."""
        reservation = Reservation("R002", "C001", "H001",
                                  "2024-02-01", "2024-02-05", "102")
        reservation.create()

        result = reservation.cancel()
        self.assertTrue(result)

        reservations = Reservation.load_all()
        self.assertNotIn("R002", reservations)

    def test_load_from_file(self):
        """Test loading a reservation from file."""
        reservation = Reservation("R003", "C001", "H001",
                                  "2024-03-01", "2024-03-05", "103")
        reservation.create()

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

        reservations = Reservation.load_all()
        self.assertEqual(len(reservations), 2)
        self.assertIn("R004", reservations)
        self.assertIn("R005", reservations)

    def test_reservation_with_hotel_integration(self):
        """Test reservation integration with hotel room management."""
        hotel = Hotel("H002", "Small Hotel", "Test Town", 5, 5)
        hotel.create()

        customer = Customer("C002", "Another Customer",
                            "another@example.com", "555-0002")
        customer.create()

        reservation = Reservation("R006", "C002", "H002",
                                  "2024-06-01", "2024-06-05", "201")
        result = reservation.create()
        self.assertTrue(result)

        hotel.reserve_room()

        hotels = Hotel.load_all()
        self.assertEqual(hotels["H002"]["available_rooms"], 4)


if __name__ == '__main__':
    unittest.main()
