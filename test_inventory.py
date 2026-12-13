import pytest
from product import Product
from inventory import Inventory


def test_valid_product():
    p = Product("Tea", "TEA001", 3.5, 10)
    assert p.line_value == 35.0
    assert not p.is_low_stock


def test_invalid_price_bool():
    with pytest.raises(TypeError):
        Product("Tea", "TEA001", True, 10)


def test_negative_price():
    with pytest.raises(ValueError):
        Product("Tea", "TEA001", -5.0, 10)


def test_invalid_sku_type_and_format():
    assert Product.is_valid_sku(123456) is False
    assert Product.is_valid_sku("AB123") is False
    assert Product.is_valid_sku("ABC123") is True


def test_inventory_operations():
    inv = Inventory()
    p = Product("Juice", "JUI001", 2.0, 4)
    inv.add(p)
    assert inv.find("JUI001") == p
    assert inv.total_value() == 8.0
    inv.remove("JUI001")
    assert inv.find("JUI001") is None
