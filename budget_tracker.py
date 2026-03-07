
def main():
    try:
        total_budget = float(input("Enter your total monthly budget (LKR): "))
    except ValueError:
        print("Invalid number. Please run the program again and enter a valid amount.")
        return

    expenses = []

    while True:
        entry = input("Enter an expense amount or type 'done' to finish: ")
        if entry.strip().lower() == "done":
            break
        try:
            amount = float(entry)
            if amount < 0:
                print("Expense cannot be negative, please try again.")
                continue
            expenses.append(amount)
        except ValueError:
            print("Invalid input. Please enter a numeric expense or 'done'.")

    total_expenses = sum(expenses)
    remaining = total_budget - total_expenses

    print(f"\nTotal expenses: {total_expenses:.2f} LKR")
    print(f"Remaining balance: {remaining:.2f} LKR")

    if remaining < 500:
        print("Warning: Low Funds")


if __name__ == "__main__":
    main()
