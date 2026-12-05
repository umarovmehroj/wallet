from main import calculate_totals, remove_by_index, show_report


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


def test_remove_first():
    expenses = [{"category": "еда"}, {"category": "транспорт"}]
    assert remove_by_index(expenses,0) == [{"category": "транспорт"}]


def test_remove_last():
    expenses = [{"category": "еда"}, {"category": "транспорт"}]
    assert remove_by_index(expenses, 1) == [{"category": "еда"}]


def test_remove_middle():
    assert remove_by_index(["a", "b", "c"], 1) == ["a", "c"]


def test_source_list_unchanged():
    expenses = ["a", "b"]
    remove_by_index(expenses, 0)
    assert expenses == ["a", "b"]


def test_report_output(capsys):
    expenses = [
        {"amount": 100, "category": "еда"},
        {"amount": 300, "category": "транспорт"},
        ]


    show_report(expenses)
    captured = capsys.readouterr()

    assert "еда: 100 руб." in captured.out
    assert "транспорт: 300 руб." in captured.out
    assert "Всего: 400 руб." in captured.out


def test_report_empty(capsys):
    show_report([])
    captured = capsys.readouterr()

    assert "Пока пусто" in captured.out


def test_report_does_not_double(capsys):
    expenses = [{"amount": 100, "category": "еда"}]

    show_report(expenses)
    captured = capsys.readouterr()

    assert "еда: 100 руб." in captured.out
    assert "Всего: 100 руб." in captured.out