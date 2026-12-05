from main import calculate_totals


def test_empty_list():
    assert calculate_totals([]) == {}


def test_one_expense():
    expenses = [{"amount": 100, "category": "еда"}]
    assert calculate_totals(expenses) == {"еда": 100}


def test_same_category():
    expenses = [
        {"amount": 100, "category": "еда"},
        {"amount": 50, "category": "еда"},
    ]
    assert calculate_totals(expenses) == {"еда": 150}


def test_different_categories():
    expenses = [
        {"amount": 100, "category": "еда"},
        {"amount": 300, "category": "транспорт"},
    ]
    assert calculate_totals(expenses) == {"еда": 100,"транспорт": 300}