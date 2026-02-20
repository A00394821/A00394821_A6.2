"""Unit tests for Hotel class."""

import unittest
import os
from hotel import Hotel


class TestHotel(unittest.TestCase):
    """Test cases for Hotel class."""

    def setUp(self):
        """Set up test environment before each test."""
        self.test_data_file = "data/hotels.json"
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)

    def tearDown(self):
        """Clean up test environment after each test."""
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)

    def test_create_hotel(self):
        """Test creating a new hotel."""
        hotel = Hotel("H001", "Grand Hotel", "New York", 100)
        result = hotel.create()
        self.assertTrue(result)

        hotels = Hotel.load_all()
        self.assertIn("H001", hotels)
        self.assertEqual(hotels["H001"]["name"], "Grand Hotel")
        self.assertEqual(hotels["H001"]["total_rooms"], 100)
        self.assertEqual(hotels["H001"]["available_rooms"], 100)

    def test_delete_hotel(self):
        """Test deleting a hotel."""
        hotel = Hotel("H002", "Beach Resort", "Miami", 50)
        hotel.create()

        result = hotel.delete()
        self.assertTrue(result)

        hotels = Hotel.load_all()
        self.assertNotIn("H002", hotels)

    def test_modify_hotel(self):
        """Test modifying hotel information."""
        hotel = Hotel("H003", "Mountain Lodge", "Denver", 75)
        hotel.create()

        result = hotel.modify(name="Mountain Resort", location="Aspen")
        self.assertTrue(result)

        hotels = Hotel.load_all()
        self.assertEqual(hotels["H003"]["name"], "Mountain Resort")
        self.assertEqual(hotels["H003"]["location"], "Aspen")
        self.assertEqual(hotels["H003"]["total_rooms"], 75)

    def test_reserve_room(self):
        """Test reserving a room in a hotel."""
        hotel = Hotel("H004", "City Hotel", "Chicago", 10)
        hotel.create()

        result = hotel.reserve_room()
        self.assertTrue(result)

        hotels = Hotel.load_all()
        self.assertEqual(hotels["H004"]["available_rooms"], 9)

    def test_cancel_reservation(self):
        """Test canceling a reservation."""
        hotel = Hotel("H005", "Downtown Hotel", "Seattle", 20, 15)
        hotel.create()

        result = hotel.cancel_reservation()
        self.assertTrue(result)

        hotels = Hotel.load_all()
        self.assertEqual(hotels["H005"]["available_rooms"], 16)

    def test_load_from_file(self):
        """Test loading a hotel from file."""
        hotel = Hotel("H006", "Airport Hotel", "LAX", 200)
        hotel.create()

        loaded = Hotel.load_from_file("H006")
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded.hotel_id, "H006")
        self.assertEqual(loaded.name, "Airport Hotel")
        self.assertEqual(loaded.location, "LAX")
        self.assertEqual(loaded.total_rooms, 200)

    def test_load_all_hotels(self):
        """Test loading all hotels."""
        hotel1 = Hotel("H007", "Hotel One", "Boston", 50)
        hotel2 = Hotel("H008", "Hotel Two", "Dallas", 75)
        hotel1.create()
        hotel2.create()

        hotels = Hotel.load_all()
        self.assertEqual(len(hotels), 2)
        self.assertIn("H007", hotels)
        self.assertIn("H008", hotels)

    def test_display_hotel(self):
        """Test displaying hotel information."""
        hotel = Hotel("H009", "Display Hotel", "Portland", 30)
        try:
            hotel.display()
            success = True
        except Exception:
            success = False
        self.assertTrue(success)

    # Negative Test Cases

    def test_create_hotel_with_invalid_data(self):
        """N1: Test creating hotel with missing/invalid data."""
        hotel1 = Hotel("H100", "Invalid Hotel", "Location", -10)
        result1 = hotel1.create()
        self.assertFalse(result1)

        hotel2 = Hotel("H101", "Invalid Hotel", "Location", "fifty")
        result2 = hotel2.create()
        self.assertFalse(result2)

        hotel3 = Hotel("", "Valid Name", "Location", 10)
        result3 = hotel3.create()
        self.assertFalse(result3)

    def test_delete_nonexistent_hotel(self):
        """N2: Test deleting a non-existent hotel."""
        hotel = Hotel("H999", "Nonexistent", "Nowhere", 10)
        result = hotel.delete()
        self.assertFalse(result)

    def test_load_corrupted_json_hotels(self):
        """N6: Test loading corrupted JSON file."""
        os.makedirs("data", exist_ok=True)
        with open(self.test_data_file, 'w', encoding='utf-8') as f:
            f.write("{ invalid json content }")

        hotels = Hotel.load_all()
        self.assertEqual(hotels, {})

    def test_reserve_room_when_full(self):
        """N7: Test reserving a room when hotel is full."""
        hotel = Hotel("H102", "Full Hotel", "City", 1, 0)
        hotel.create()

        result = hotel.reserve_room()
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()
