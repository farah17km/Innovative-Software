from datetime import date
from db_connection import get_connection


def add_user(full_name, room_number, role="User"):
    if not full_name or not full_name.strip():
        raise ValueError("Full name is required.")
    if not room_number or not str(room_number).strip():
        raise ValueError("Room number is required.")
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO Users (full_name, room_number, role) VALUES (?, ?, ?)",
            (full_name.strip(), str(room_number).strip(), role))
        return cur.lastrowid


def get_all_users():
    with get_connection() as conn:
        return conn.execute(
            "SELECT user_id, full_name, room_number, role FROM Users ORDER BY user_id"
        ).fetchall()


def update_user_room(user_id, new_room):
    if not new_room or not str(new_room).strip():
        raise ValueError("Room number is required.")
    with get_connection() as conn:
        cur = conn.execute("UPDATE Users SET room_number = ? WHERE user_id = ?",
                           (str(new_room).strip(), user_id))
        return cur.rowcount > 0


def delete_user(user_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM Users WHERE user_id = ?", (user_id,))
        return cur.rowcount > 0


def add_item(item_name, default_price):
    if not item_name or not item_name.strip():
        raise ValueError("Item name is required.")
    price = float(default_price)
    if price < 0:
        raise ValueError("Item price cannot be negative.")
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO Items (item_name, default_price) VALUES (?, ?)",
                           (item_name.strip(), price))
        return cur.lastrowid


def get_all_items():
    with get_connection() as conn:
        return conn.execute(
            "SELECT item_id, item_name, default_price FROM Items ORDER BY item_id"
        ).fetchall()


def record_invoice(paid_by_user_id, title, total_amount, item_id=None, quantity=1):
    amount = float(total_amount)
    qty = int(quantity)
    if not title or not title.strip():
        raise ValueError("Invoice title is required.")
    if amount <= 0:
        raise ValueError("Invoice amount must be greater than zero.")
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO Invoices (paid_by_user_id, title, total_amount, invoice_date) VALUES (?, ?, ?, ?)",
            (paid_by_user_id, title.strip(), amount, date.today().isoformat()))
        invoice_id = cur.lastrowid
        if item_id is not None:
            conn.execute(
                "INSERT INTO Invoice_Items (invoice_id, item_id, quantity, subtotal) VALUES (?, ?, ?, ?)",
                (invoice_id, item_id, qty, amount))
        return invoice_id


def get_all_invoices():
    with get_connection() as conn:
        return conn.execute(
            "SELECT i.invoice_id, u.full_name, i.title, i.total_amount, i.invoice_date "
            "FROM Invoices AS i JOIN Users AS u ON i.paid_by_user_id = u.user_id "
            "ORDER BY i.invoice_id").fetchall()


def delete_invoice(invoice_id):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM Invoices WHERE invoice_id = ?", (invoice_id,))
        return cur.rowcount > 0


def calculate_split():
    users = get_all_users()
    invoices = get_all_invoices()
    if not users:
        return None
    total = round(sum(float(row[3]) for row in invoices), 2)
    return {"total_expenses": total, "members_count": len(users),
            "share_per_member": round(total / len(users), 2)}
