import json
from datetime import datetime

expenses = []
next_id = 1

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

def load_expenses():
    global expenses, next_id

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
            if expenses:
                next_id = max(exp["id"] for exp in expenses) + 1
            else:
                next_id = 1
    except (FileNotFoundError, json.JSONDecodeError):
        expenses = []
        next_id = 1

def show_menu():
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expenses")
    print("4. Exit")

def show_del_menu():
    print("\nDelete Expenses:")
    print("1. Delete Item")
    print("2. Clear All")
    print("3. Back")

def ask_yes_no(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "n"):
            return ans
        print("Invalid input.")

def add_expense():
    global next_id

    while True:
        name = input("Enter Expense Name (or type 'back'): ").strip()

        if name.lower() == "back":
            print("Returning to main menu...")
            return #back to main loop

        if not name:
            print("Name cannot be empty.")
            continue

        while True:
            amount_input = input("Enter Expense Amount (or type 'back'): ").strip()

            if amount_input.lower() == 'back':
                print("Returning to name input...")
                break

            try:
                amount = float(amount_input)

                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                expenses.append({
                    "id": next_id,
                    "name": name,
                    "amount": amount,
                    "datetime": timestamp
                })

                save_expenses()
                print("Expense added successfully.")

                next_id += 1

                again = ask_yes_no("Would you like to add another expense? (y/n): ")
                if again == "n":
                    return
                break

            except ValueError:
                print("Invalid amount, please enter a number.")

def delete_expense():
    while True:
        if not expenses:
            print("No expenses remaining, returning to main menu..")
            return

        show_del_menu()

        del_choice = input("Choose: ")

        if del_choice == "1":
            view_expenses()
            delete_item()

        elif del_choice == "2":
            delete_all()

        elif del_choice == "3":
            print("Returning to main menu...")
            return #back to main menu

        else:
            print("Invalid Number.")

def delete_expense_by_id(expense_id):
    for i, exp in enumerate(expenses):
        if exp["id"] == expense_id:
            return expenses.pop(i)
    return None

def filter_by_name(name):
    return [exp for exp in expenses if exp["name"].lower() == name.lower()]

def delete_item():
    while True:
        name = input("Enter expense name (or type 'back'): ").strip()

        if name.lower() == 'back':
            return

        matches = filter_by_name(name)
        valid_ids = {exp["id"] for exp in matches}

        if not matches:
            print("No matching expenses found.")
            continue

        print("\nMatching Expenses")
        view_exp_list(matches)

        while True:
            del_id = input("Enter ID to delete (or type 'back'): ").strip()

            if del_id.lower() == 'back':
                break

            try:
                del_id_int = int(del_id)

                if del_id_int not in valid_ids:
                    print("Please choose an ID from matching expenses.")
                    continue

                deleted = delete_expense_by_id(del_id_int)
                if deleted:
                    save_expenses()
                    print(f"{deleted['name']} deleted successfully")
                    if not expenses:
                        return

                    again = ask_yes_no("Would you like to delete another expense? (y/n): ")
                    if again == "y":
                        break
                    else:
                        return
                else:
                    print("ID not found.")

            except ValueError:
                print("Invalid ID.")

def delete_all():
    confirm = ask_yes_no("Are you sure? (y/n): ")

    if confirm == "y":
        expenses.clear()
        save_expenses()
        print("All expenses data has been deleted.")

def view_expenses():
    print("\n--- List of Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    view_exp_list(expenses, True)

def view_exp_list(exp_lst, tot_bool=False):
    if not exp_lst:
        return

    max_length = max(len(exp["name"]) for exp in exp_lst)

    #header
    print(f"{'ID':<5}{'Name':<{max_length}} | {'Amount':>10} | {'Date/Time':<19}")
    print("-" * (max_length + 40)) #line

    total = 0

    for exp in exp_lst:
        print(f"{exp['id']:<5}{exp['name']:<{max_length}} | {exp['amount']:>10.2f} | {exp.get('datetime', 'N/A'):<19}")
        total += exp["amount"]

    if tot_bool:
        print("-" * (max_length + 40)) #line
        print(f"{'Total':<{max_length + 5}} | {total:>10.2f}")

load_expenses()

while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        delete_expense()

    elif choice == "4":
        print("Exiting....")
        break

    else:
        print("Invalid Number.")
