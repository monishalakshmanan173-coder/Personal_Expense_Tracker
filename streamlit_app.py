import streamlit as st
import csv
import os
from datetime import date, datetime
from collections import defaultdict
import calendar

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# Create CSV file
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses
def load_expenses():
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Save expense
def save_expense(expense):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(expense)


# Application title
st.title("💰 Personal Expense Tracker")
st.write("Track your daily expenses and manage your spending easily.")

expenses = load_expenses()

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Choose an option",
    ["Dashboard", "Add Expense", "View Expenses",
     "Filter Expenses", "Expense Summary"]
)


# Dashboard
if menu == "Dashboard":

    st.subheader("Dashboard Overview")

    total = sum(float(e["amount"]) for e in expenses)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Expenses", f"₹{total:.2f}")
    col2.metric("Total Transactions", len(expenses))

    biggest = max(
        (float(e["amount"]) for e in expenses),
        default=0
    )

    col3.metric("Biggest Expense", f"₹{biggest:.2f}")

    st.subheader("Recent Transactions")

    if expenses:
        st.dataframe(
            expenses[::-1][:5],
            use_container_width=True
        )
    else:
        st.info("No expenses added yet.")


# Add Expense
elif menu == "Add Expense":

    st.subheader("➕ Add New Expense")

    with st.form("expense_form"):

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        category = st.selectbox(
            "Category",
            CATEGORIES
        )

        description = st.text_input("Description")

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            step=1.0
        )

        submitted = st.form_submit_button("Add Expense")

        if submitted:

            if not description.strip():
                st.error("Please enter a description.")

            else:
                expense = {
                    "date": expense_date.strftime("%Y-%m-%d"),
                    "category": category,
                    "description": description.strip(),
                    "amount": f"{amount:.2f}"
                }

                save_expense(expense)

                st.success("Expense added successfully!")
                st.rerun()


# View Expenses
elif menu == "View Expenses":

    st.subheader("📋 All Expenses")

    if expenses:
        st.dataframe(
            expenses,
            use_container_width=True
        )
    else:
        st.info("No expenses available.")


# Filter Expenses
elif menu == "Filter Expenses":

    st.subheader("🔍 Filter Expenses")

    filter_type = st.radio(
        "Filter by",
        ["Category", "Month"]
    )

    if filter_type == "Category":

        selected_category = st.selectbox(
            "Select Category",
            CATEGORIES
        )

        filtered = [
            e for e in expenses
            if e["category"] == selected_category
        ]

    else:

        selected_month = st.selectbox(
            "Select Month",
            sorted(set(e["date"][:7] for e in expenses))
            if expenses else []
        )

        filtered = [
            e for e in expenses
            if e["date"].startswith(selected_month)
        ]

    if filtered:
        st.dataframe(filtered, use_container_width=True)
    else:
        st.info("No matching expenses found.")


# Expense Summary
elif menu == "Expense Summary":

    st.subheader("📊 Expense Summary")

    if expenses:

        totals = defaultdict(float)

        for e in expenses:
            totals[e["category"]] += float(e["amount"])

        st.write("### Category-wise Spending")

        for category, total in totals.items():
            st.write(f"**{category}: ₹{total:.2f}**")

        st.bar_chart(totals)

        grand_total = sum(totals.values())

        st.success(
            f"Grand Total: ₹{grand_total:.2f}"
        )

        biggest = max(
            expenses,
            key=lambda e: float(e["amount"])
        )

        st.info(
            f"Biggest Expense: {biggest['description']} "
            f"(₹{float(biggest['amount']):.2f})"
        )

    else:
        st.info("Add expenses to view the summary.")
