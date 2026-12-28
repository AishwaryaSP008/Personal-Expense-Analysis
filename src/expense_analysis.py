```python
import pandas as pd
from pathlib import Path

# Get the location of the CSV file
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.csv"


# Function to analyse expenses
def expense_analysis():

    print("\n----- EXPENSE ANALYSIS -----")

    # Check whether CSV file exists
    if not DATA_FILE.exists():
        print("No expenses found.")
        return

    # Read expenses
    df = pd.read_csv(DATA_FILE)

    if df.empty:
        print("No expenses recorded yet.")
        return

    # Convert date column into datetime format
    df["date"] = pd.to_datetime(df["date"])

    # Calculate expense statistics
    total_expenses = df["amount"].sum()
    total_transactions = len(df)
    average_expense = df["amount"].mean()
    highest_expense = df["amount"].max()
    lowest_expense = df["amount"].min()

    # Display results
    print("\n----- EXPENSE SUMMARY -----")

    print(f"Total Amount Spent: Rs. {total_expenses:.2f}")
    print(f"Total Transactions: {total_transactions}")
    print(f"Average Expense: Rs. {average_expense:.2f}")
    print(f"Highest Expense: Rs. {highest_expense:.2f}")
    print(f"Lowest Expense: Rs. {lowest_expense:.2f}")

    # Category-wise expense analysis
    print("\n----- CATEGORY-WISE EXPENSE ANALYSIS -----")

    category_expenses = df.groupby("category")["amount"].sum()
    category_expenses = category_expenses.sort_values(ascending=False)

    category_percentage = (category_expenses / total_expenses) * 100

    category_summary = pd.DataFrame({
        "Total Amount": category_expenses,
        "Percentage": category_percentage
    })

    print(category_summary.to_string(
        formatters={
            "Total Amount": lambda x: f"Rs. {x:.2f}",
            "Percentage": lambda x: f"{x:.2f}%"
        }
    ))

    # Payment method-wise expense analysis
    print("\n----- PAYMENT METHOD-WISE EXPENSES -----")

    payment_expenses = df.groupby("payment_method")["amount"].sum()
    payment_expenses = payment_expenses.sort_values(ascending=False)

    print(payment_expenses.to_string())

    # Monthly expense analysis
    print("\n----- MONTHLY EXPENSE ANALYSIS -----")

    monthly_expenses = df.groupby(
        df["date"].dt.to_period("M")
    )["amount"].sum()

    monthly_expenses = monthly_expenses.sort_index()

    print("\nMonthly Spending:")
    print(monthly_expenses.to_string())

    highest_month = monthly_expenses.idxmax()
    lowest_month = monthly_expenses.idxmin()

    print(f"\nHighest Spending Month: {highest_month}")
    print(f"Highest Monthly Amount: Rs. {monthly_expenses.max():.2f}")

    print(f"\nLowest Spending Month: {lowest_month}")
    print(f"Lowest Monthly Amount: Rs. {monthly_expenses.min():.2f}")

    # Highest individual expense details
    print("\n----- HIGHEST INDIVIDUAL EXPENSE -----")

    highest_row = df.loc[df["amount"].idxmax()]

    print(f"Date: {highest_row['date'].date()}")
    print(f"Category: {highest_row['category']}")
    print(f"Description: {highest_row['description']}")
    print(f"Amount: Rs. {highest_row['amount']:.2f}")

    # Lowest individual expense details
    print("\n----- LOWEST INDIVIDUAL EXPENSE -----")

    lowest_row = df.loc[df["amount"].idxmin()]

    print(f"Date: {lowest_row['date'].date()}")
    print(f"Category: {lowest_row['category']}")
    print(f"Description: {lowest_row['description']}")
    print(f"Amount: Rs. {lowest_row['amount']:.2f}")

    # Daily expense analysis
    print("\n----- DAILY EXPENSE ANALYSIS -----")

    daily_expenses = df.groupby(
        df["date"].dt.date
    )["amount"].sum()

    print(daily_expenses.to_string())

    # Monthly expense comparison
    print("\n----- MONTHLY EXPENSE COMPARISON -----")

    monthly_comparison = monthly_expenses.diff()

    comparison_df = pd.DataFrame({
        "Monthly Amount": monthly_expenses,
        "Difference from Previous Month": monthly_comparison
    })

    print(comparison_df.to_string())

    # Most frequently used payment method
    print("\n----- MOST USED PAYMENT METHOD -----")

    most_used_payment = df["payment_method"].value_counts().idxmax()
    payment_count = df["payment_method"].value_counts().max()

    print(f"Payment Method: {most_used_payment}")
    print(f"Number of Transactions: {payment_count}")

    # Most frequently spent category
    print("\n----- MOST FREQUENTLY SPENT CATEGORY -----")

    most_used_category = df["category"].value_counts().idxmax()
    category_count = df["category"].value_counts().max()

    print(f"Category: {most_used_category}")
    print(f"Number of Transactions: {category_count}")


# Run the function
if __name__ == "__main__":
    expense_analysis()
