import os
import sys
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

import db_connection
import models_logic


@pytest.fixture
def temp_db(tmp_path, monkeypatch):
    path = tmp_path / "test_dorm_expenses.db"
    monkeypatch.setattr(db_connection, "DB_NAME", str(path))
    db_connection.init_db()
    return path


def test_add_and_get_users(temp_db):
    models_logic.add_user("Rama", "101")
    models_logic.add_user("Lina", "102")
    users = models_logic.get_all_users()
    assert len(users) == 2
    assert users[0][1] == "Rama"
    assert users[1][2] == "102"


def test_update_user_room(temp_db):
    uid = models_logic.add_user("Rama", "101")
    assert models_logic.update_user_room(uid, "105") is True
    assert models_logic.get_all_users()[0][2] == "105"


def test_delete_user(temp_db):
    uid = models_logic.add_user("Rama", "101")
    assert models_logic.delete_user(uid) is True
    assert models_logic.get_all_users() == []


def test_record_and_get_invoice(temp_db):
    uid = models_logic.add_user("Rama", "101")
    invoice_id = models_logic.record_invoice(uid, "Electricity", 30)
    rows = models_logic.get_all_invoices()
    assert len(rows) == 1
    assert rows[0][0] == invoice_id
    assert rows[0][1] == "Rama"
    assert rows[0][3] == 30.0


def test_delete_invoice(temp_db):
    uid = models_logic.add_user("Rama", "101")
    invoice_id = models_logic.record_invoice(uid, "Water", 12.5)
    assert models_logic.delete_invoice(invoice_id) is True
    assert models_logic.get_all_invoices() == []


def test_calculate_equal_split(temp_db):
    uid = models_logic.add_user("Rama", "101")
    models_logic.add_user("Lina", "102")
    models_logic.record_invoice(uid, "Internet", 40)
    assert models_logic.calculate_split() == {
        "total_expenses": 40.0, "members_count": 2, "share_per_member": 20.0
    }


def test_split_without_members(temp_db):
    assert models_logic.calculate_split() is None


def test_reject_zero_invoice(temp_db):
    uid = models_logic.add_user("Rama", "101")
    with pytest.raises(ValueError):
        models_logic.record_invoice(uid, "Invalid bill", 0)
