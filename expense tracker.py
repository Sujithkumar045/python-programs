def expense_tracker():
    total = 0
    print("Welcome to Expense Tracker!")
    print("Enter your expenses one by one.")
    print("Type 'done' when finished.\n")

    while True:
        entry = input("Enter expense amount: ")

        if entry.lower() == "done":
            break

        try:
            amount = float(entry)
            total += amount
            print(f"Added {amount:.2f}. Current total: {total:.2f}")
        except ValueError:
            print("Invalid input. Please enter a number or 'done'.")

    print("\nExpense tracking complete.")
    print(f"Total Spent: {total:.2f}")


expense_tracker()
