"""Unit tests for Customer class."""

import unittest
import os
from customer import Customer


class TestCustomer(unittest.TestCase):
    """Test cases for Customer class."""

    def setUp(self):
        """Set up test environment before each test."""
        self.test_data_file = "data/customers.json"
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)

    def tearDown(self):
        """Clean up test environment after each test."""
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)

    def test_create_customer(self):
        """Test creating a new customer."""
        customer = Customer("C001", "John Doe", "john@example.com",
                            "555-1234")
        result = customer.create()
        self.assertTrue(result)

        customers = Customer.load_all()
        self.assertIn("C001", customers)
        self.assertEqual(customers["C001"]["name"], "John Doe")

    def test_delete_customer(self):
        """Test deleting a customer."""
        customer = Customer("C002", "Jane Smith", "jane@example.com",
                            "555-5678")
        customer.create()

        result = customer.delete()
        self.assertTrue(result)

        customers = Customer.load_all()
        self.assertNotIn("C002", customers)

    def test_modify_customer(self):
        """Test modifying customer information."""
        customer = Customer("C003", "Bob Johnson", "bob@example.com",
                            "555-9999")
        customer.create()

        result = customer.modify(name="Robert Johnson",
                                 email="robert@example.com")
        self.assertTrue(result)

        customers = Customer.load_all()
        self.assertEqual(customers["C003"]["name"], "Robert Johnson")
        self.assertEqual(customers["C003"]["email"], "robert@example.com")

    def test_load_from_file(self):
        """Test loading a customer from file."""
        customer = Customer("C004", "Alice Brown", "alice@example.com",
                            "555-1111")
        customer.create()

        loaded = Customer.load_from_file("C004")
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded.customer_id, "C004")
        self.assertEqual(loaded.name, "Alice Brown")
        self.assertEqual(loaded.email, "alice@example.com")

    def test_load_all_customers(self):
        """Test loading all customers."""
        customer1 = Customer("C005", "Customer One", "c1@example.com",
                             "555-0001")
        customer2 = Customer("C006", "Customer Two", "c2@example.com",
                             "555-0002")
        customer1.create()
        customer2.create()

        customers = Customer.load_all()
        self.assertEqual(len(customers), 2)
        self.assertIn("C005", customers)
        self.assertIn("C006", customers)

    def test_display_customer(self):
        """Test displaying customer information."""
        customer = Customer("C007", "Display Test", "display@example.com",
                            "555-7777")
        try:
            customer.display()
            success = True
        except Exception:
            success = False
        self.assertTrue(success)

    # Negative Test Cases

    def test_create_customer_with_invalid_data_types(self):
        """N3: Test creating customer with invalid data types."""
        customer1 = Customer(None, "Name", "email@test.com", "555-1234")
        result1 = customer1.create()
        self.assertFalse(result1)

        customer2 = Customer("C100", 12345, "email@test.com", "555-1234")
        result2 = customer2.create()
        self.assertFalse(result2)

        customer3 = Customer("C101", "Name", "", "555-1234")
        result3 = customer3.create()
        self.assertFalse(result3)

    def test_load_corrupted_json_customers(self):
        """N6: Test loading corrupted JSON file."""
        os.makedirs("data", exist_ok=True)
        with open(self.test_data_file, 'w', encoding='utf-8') as f:
            f.write("{ this is not valid json }")

        customers = Customer.load_all()
        self.assertEqual(customers, {})


if __name__ == '__main__':
    unittest.main()
