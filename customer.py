# REQ-1: Customer abstraction
"""Customer class for Hotel Reservation System."""

import json
import os


class Customer:
    """Represents a customer in the hotel reservation system."""

    DATA_FILE = "data/customers.json"

    def __init__(self, customer_id, name, email, phone):
        """
        Initialize a Customer object.

        Args:
            customer_id (str): Unique customer identifier
            name (str): Customer name
            email (str): Customer email address
            phone (str): Customer phone number
        """
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone

    # REQ-5: Validate input data; errors printed, execution continues
    def _validate(self):
        """
        Validate customer data.

        Returns:
            bool: True if valid, False otherwise
        """
        if not self.customer_id or not isinstance(self.customer_id, str):
            print("Error: customer_id must be a non-empty string")
            return False
        if not self.name or not isinstance(self.name, str):
            print("Error: name must be a non-empty string")
            return False
        if not self.email or not isinstance(self.email, str):
            print("Error: email must be a non-empty string")
            return False
        if not self.phone or not isinstance(self.phone, str):
            print("Error: phone must be a non-empty string")
            return False
        return True

    def create(self):  # REQ-2: Create Customer
        """
        Create and save a new customer to the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        if not self._validate():
            return False

        try:
            customers = self.load_all()
            if self.customer_id in customers:
                print(f"Error: Customer {self.customer_id} already exists")
                return False

            customers[self.customer_id] = {
                "customer_id": self.customer_id,
                "name": self.name,
                "email": self.email,
                "phone": self.phone
            }
            self.save_to_file(customers)
            return True
        except OSError as e:
            print(f"Error creating customer: {e}")
            return False

    def delete(self):  # REQ-2: Delete Customer
        """
        Delete the customer from the data file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            customers = self.load_all()
            if self.customer_id in customers:
                del customers[self.customer_id]
                self.save_to_file(customers)
                return True
            print(f"Customer {self.customer_id} not found")
            return False
        except OSError as e:
            print(f"Error deleting customer: {e}")
            return False

    def display(self):  # REQ-2: Display Customer
        """Display customer information."""
        print(f"\nCustomer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")

    def modify(self, name=None, email=None,  # REQ-2: Modify Customer
               phone=None):
        """
        Modify customer information.

        Args:
            name (str, optional): New customer name
            email (str, optional): New email address
            phone (str, optional): New phone number

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            customers = self.load_all()
            if self.customer_id not in customers:
                print(f"Customer {self.customer_id} not found")
                return False

            if name is not None:
                self.name = name
                customers[self.customer_id]["name"] = name
            if email is not None:
                self.email = email
                customers[self.customer_id]["email"] = email
            if phone is not None:
                self.phone = phone
                customers[self.customer_id]["phone"] = phone

            self.save_to_file(customers)
            return True
        except OSError as e:
            print(f"Error modifying customer: {e}")
            return False

    @staticmethod
    def save_to_file(customers):
        """
        Save customers dictionary to JSON file.

        Args:
            customers (dict): Dictionary of customers to save
        """
        os.makedirs(os.path.dirname(Customer.DATA_FILE), exist_ok=True)
        with open(Customer.DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(customers, f, indent=2)

    @staticmethod
    def load_from_file(customer_id):
        """
        Load a specific customer from the data file.

        Args:
            customer_id (str): Customer ID to load

        Returns:
            Customer: Customer object if found, None otherwise
        """
        try:
            customers = Customer.load_all()
            if customer_id in customers:
                data = customers[customer_id]
                return Customer(
                    data["customer_id"],
                    data["name"],
                    data["email"],
                    data["phone"]
                )
            print(f"Customer {customer_id} not found")
            return None
        except (KeyError, OSError) as e:
            print(f"Error loading customer: {e}")
            return None

    @staticmethod
    def load_all():
        """
        Load all customers from the data file.

        Returns:
            dict: Dictionary of all customers (empty dict if file not found)
        """
        try:
            if os.path.exists(Customer.DATA_FILE):
                with open(Customer.DATA_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except json.JSONDecodeError as e:  # REQ-5: corrupted file
            print(f"Error decoding JSON file: {e}")
            return {}
        except OSError as e:  # REQ-5: file I/O error
            print(f"Error loading customers: {e}")
            return {}
