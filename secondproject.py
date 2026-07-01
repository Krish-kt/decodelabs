def expense_tracker():
    total = 0
    print("=== EXPENSE TRACKER ===")
    print("Enter expense amounts one at a time.")
    print("Type 'done' when you're finished.\n")

    while True:
        entry = input("Enter expense amount: ")

        if entry.lower() == 'done':
            break

        try:
            expense = float(entry)
            if expense < 0:
                print("Expense cannot be negative. Try again.")
                continue
            total = total + expense  # accumulator pattern
            print(f"Added ${expense:.2f} | Running Total: ${total:.2f}\n")
        except ValueError:
            print("Invalid input. Please enter a number or 'done'.\n")

    print(f"\n=== Total Spent: ${total:.2f} ===")

expense_tracker()