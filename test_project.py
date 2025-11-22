import pytest
from unittest.mock import patch
import builtins

from CurrencyChecker import get_data, validate_input, find_currency


def test_get_data():
    fake_data = [{"currencies": [{"code": "USD"}]}]
    with patch("CurrencyChecker.request_data", return_value=fake_data):
        result = get_data()
        assert result == fake_data


def test_validate_input_valid():
    with patch.object(builtins, "input", return_value="usd"):
        assert validate_input() == "USD"


def test_validate_input_invalid_then_valid():
    inputs = ["abc1", "12", "eur"]
    with patch.object(builtins, "input", side_effect=inputs):
        assert validate_input() == "EUR"


def test_find_currency_found():
    coins = [{
        "currencies": [
            {"code": "USD", "rate": 2.5},
            {"code": "EUR", "rate": 3.0},
            {"code": "CHF", "rate": 3.0},
        ]
    }]
    result = find_currency(coins, "EUR")
    assert result["rate"] == 3.0


def test_find_currency_not_found():
    coins = [{
        "currencies": [
            {"code": "USD"},
            {"code": "EUR"},
            {"code": "CHF"},
        ]
    }]
    assert find_currency(coins, "JPY") is None
