# MiniMart Inventory System

A Python 3.10 Object-Oriented Programming (OOP) project for managing store inventory, validating product data, and generating financial and stock reports.

## Design Decisions

* **Encapsulation & Validation (`Product`):** Used `@property` getters and setters for `price` and `quantity` to enforce strict type and value validation (explicitly rejecting boolean values since `bool` subclasses `int` in Python). SKU validation uses `isinstance(sku, str)` and an explicit `[A-Za-z]{3}[0-9]{3}` regex pattern to ensure only ASCII letters and digits are accepted.
* **Private Storage & O(1) Lookups (`Inventory`):** Stored products inside a private dictionary (`_products`) keyed by SKU to prevent direct external mutation while allowing fast `O(1)` lookup, addition, and removal, exposing a read-only list via the `products` property.

## How to Run

```bash
python main.py
