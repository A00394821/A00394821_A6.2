# Hotel Reservation System

A Python-based hotel reservation management system with CRUD operations
for hotels, customers, and reservations, backed by JSON file persistence.

## Running the Tests

```bash
python -m unittest discover -s tests -v
```

Expected: **50 tests, 0 failures, 0 errors**

### With Coverage

```bash
pip install coverage
coverage run -m unittest discover -s tests
coverage report -m
```

Expected: **≥85% coverage** across all source files (hotel.py ~85%, customer.py ~86%, reservation.py ~86%).

## Optional: Interactive Console Menu

`main.py` includes an interactive menu that allows manual management of hotels,
customers, and reservations through the terminal. To launch it:

```bash
python main.py
```

From the menu you can create, modify, and delete hotels and customers, as well
as create and cancel reservations.
