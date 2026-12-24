from db_connection import init_db
import models_logic as logic


def main():
    init_db()
    while True:
        print("\n=== Student Dorm Shared Expense Splitting System ===")
        print("1. Add Dorm Member (Create)")
        print("2. View Dorm Members (Read)")
        print("3. Update Member Room (Update)")
        print("4. Delete Member (Delete)")
        print("5. Record Shared Bill / Invoice (Create)")
        print("6. View Shared Bills (Read)")
        print("7. Delete Invoice (Delete)")
        print("8. Calculate Each Member's Share")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                logic.add_user(input("Full Name: "), input("Room Number: "))
                print("Member added.")
            elif choice == "2":
                for u in logic.get_all_users():
                    print(f"ID: {u[0]} | Name: {u[1]} | Room: {u[2]} | Role: {u[3]}")
            elif choice == "3":
                ok = logic.update_user_room(int(input("User ID: ")), input("New Room Number: "))
                print("Room updated." if ok else "Member not found.")
            elif choice == "4":
                ok = logic.delete_user(int(input("User ID to delete: ")))
                print("Member deleted." if ok else "Member not found.")
            elif choice == "5":
                uid = int(input("Paid by User ID: "))
                title = input("Bill Title: ")
                amount = float(input("Total Amount: "))
                logic.record_invoice(uid, title, amount)
                print("Invoice recorded.")
            elif choice == "6":
                for inv in logic.get_all_invoices():
                    print(f"ID: {inv[0]} | Paid by: {inv[1]} | Title: {inv[2]} | Amount: {inv[3]} | Date: {inv[4]}")
            elif choice == "7":
                ok = logic.delete_invoice(int(input("Invoice ID to delete: ")))
                print("Invoice deleted." if ok else "Invoice not found.")
            elif choice == "8":
                result = logic.calculate_split()
                if result is None:
                    print("No members found.")
                else:
                    print(f"Total Expenses: {result['total_expenses']:.2f}")
                    print(f"Members Count: {result['members_count']}")
                    print(f"Each Member's Share: {result['share_per_member']:.2f}")
            elif choice == "0":
                print("Goodbye.")
                break
            else:
                print("Invalid option.")
        except (ValueError, TypeError) as exc:
            print(f"Invalid input: {exc}")
        except Exception as exc:
            print(f"Operation failed: {exc}")


if __name__ == "__main__":
    main()
