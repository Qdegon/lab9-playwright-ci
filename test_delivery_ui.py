import pytest
from playwright.sync_api import Page, expect

APP_URL = "http://127.0.0.1:8000/delivery.html"

@pytest.mark.parametrize("amount,zone,express,expected", [
    # Город (city)
    ("1000", "city", False, "Стоимость доставки: 500"),
    ("9999", "city", False, "Стоимость доставки: 500"),
    ("10000", "city", False, "Стоимость доставки: 0"),     # Граничный тест 1
    ("15000", "city", False, "Стоимость доставки: 0"),
    # Регион (region)
    ("1000", "region", False, "Стоимость доставки: 1000"),
    ("9999", "region", False, "Стоимость доставки: 1000"),
    ("10000", "region", False, "Стоимость доставки: 0"),   # Граничный тест 2
    ("15000", "region", False, "Стоимость доставки: 0"),
    # Отдаленный район и экспресс
    ("5000", "remote", False, "Стоимость доставки: 2000"),
    ("15000", "remote", False, "Стоимость доставки: 2000"),
    ("10000", "city", True, "Стоимость доставки: 500"),
    # Некорректный ввод
    ("0", "city", False, "Ошибка: некорректная сумма"),
])
def test_delivery_calculation(page: Page, amount: str, zone: str, express: bool, expected: str):
    page.goto(APP_URL)
    page.fill("#order-amount", amount)
    page.select_option("#zone", zone)
    if express:
        page.check("#express")
    page.click("#calc-btn")
    expect(page.locator("#result")).to_have_text(expected)