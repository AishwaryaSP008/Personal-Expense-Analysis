import pandas as pd
from pathlib import Path
from datetime import datetime, date

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.csv"


def get_expense_data():
    if not DATA_FILE.exists():
        return None

    df = pd.read_csv(DATA_FILE)

    # Add budget columns if they don't exist
    if "daily_budget" not in df.columns:
        df["daily_budget"] = 0.0

    if "monthly_budget" not in df.columns:
        df["monthly_budget"] = 0.0

    if df.empty:
        return df

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    return df


def save_budget(budget_type, amount):
    df = get_expense_data()

    if df is None:
        print("Expenses file not found.")
        return

    if df.empty:
        print("Add at least one expense before setting a budget.")
        return

    df[budget_type] = 0.0
    df.loc[0, budget_type] = amount

    df.to_csv(DATA_FILE, index=False)

    print("Budget saved successfully!")


def set_daily_budget():
    try:
        amount = float(input("Enter daily budget: Rs. "))

        if amount <= 0:
            print("Budget must be greater than zero.")
            return

        save_budget("daily_budget", amount)

    except ValueError:
        print("Enter a valid amount.")


def set_monthly_budget():
    try:
        amount = float(input("Enter monthly budget: Rs. "))

        if amount <= 0:
            print("Budget must be greater than zero.")
            return

        save_budget("monthly_budget", amount)

    except ValueError:
        print("Enter a valid amount.")


def daily_budget_analysis():
    print("\n----- DAILY BUDGET ANALYSIS -----")

    df = get_expense_data()

    if df is None or df.empty:
        print("No expenses recorded.")
        return

    daily_budget = float(df["daily_budget"].iloc[0])

    if daily_budget <= 0:
        print("Please set your daily budget first.")
        return

    today = date.today()

    today_expenses = df[df["date"].dt.date == today]
    spending = today_expenses["amount"].sum()

    remaining = daily_budget - spending

    print(f"\nDaily Budget: Rs. {daily_budget:.2f}")
    print(f"Today's Spending: Rs. {spending:.2f}")
    print(f"Remaining Budget: Rs. {remaining:.2f}")
    print(f"Budget Used: {(spending / daily_budget) * 100:.2f}%")

    if remaining < 0:
        print("WARNING: Daily budget exceeded!")
    elif spending >= daily_budget * 0.8:
        print("WARNING: You have used 80% of your daily budget!")
    else:
        print("You are within your daily budget.")


def monthly_budget_analysis():
    print("\n----- MONTHLY BUDGET ANALYSIS -----")

    df = get_expense_data()

    if df is None or df.empty:
        print("No expenses recorded.")
        return

    monthly_budget = float(df["monthly_budget"].iloc[0])

    if monthly_budget <= 0:
        print("Please set your monthly budget first.")
        return

    current_month = datetime.now().strftime("%Y-%m")

    month_expenses = df[
        df["date"].dt.strftime("%Y-%m") == current_month
    ]

    spending = month_expenses["amount"].sum()
    remaining = monthly_budget - spending

    print(f"\nMonth: {current_month}")
    print(f"Monthly Budget: Rs. {monthly_budget:.2f}")
    print(f"Monthly Spending: Rs. {spending:.2f}")
    print(f"Remaining Budget: Rs. {remaining:.2f}")
    print(f"Budget Used: {(spending / monthly_budget) * 100:.2f}%")

    if remaining < 0:
        print("WARNING: Monthly budget exceeded!")
    elif spending >= monthly_budget * 0.8:
        print("WARNING: You have used 80% of your monthly budget!")
    else:
        print("You are within your monthly budget.")


def budget_menu():
    while True:
        print("\n===== BUDGET MANAGEMENT =====")
        print("1. Set Daily Budget")
        print("2. Set Monthly Budget")
        print("3. Daily Budget Analysis")
        print("4. Monthly Budget Analysis")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            set_daily_budget()
        elif choice == "2":
            set_monthly_budget()
        elif choice == "3":
            daily_budget_analysis()
        elif choice == "4":
            monthly_budget_analysis()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    budget_menu()