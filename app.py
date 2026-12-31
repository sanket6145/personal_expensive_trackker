
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from datetime import date

from database import (
    create_table,
    add_expense,
    get_all_expenses,
    update_expense,
    delete_expense
)

from expense import expense

from analysis import (
    convert_to_dataframe,
    get_total_expense,
    get_average_expense,
    get_category_analysis,
    get_monthly_analysis,
    get_highest_expense,
    get_highest_category
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

create_table()


# LOAD DATA

def load_data():
    data = get_all_expenses()
    return convert_to_dataframe(data)


df = load_data()


# SIDEBAR

st.sidebar.title("💰 Expense Tracker")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Expense",
        "Manage Expenses"
    ]
)


# DASHBOARD

if page == "Dashboard":

    st.title("📊 Expense Analytics Dashboard")

    st.write("Analyze your personal expenses.")

    df = load_data()

    if df.empty:

        st.info("No expenses available. Add your first expense.")

    else:

        total = get_total_expense(df)

        average = get_average_expense(df)

        highest = get_highest_expense(df)

        highest_category = get_highest_category(df)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Expenses",
            f"₹{total:,.2f}"
        )

        col2.metric(
            "Average Expense",
            f"₹{average:,.2f}"
        )

        col3.metric(
            "Highest Expense",
            f"₹{highest['amount']:,.2f}"
        )

        col4.metric(
            "Top Category",
            highest_category
        )

        st.divider()

        # CATEGORY ANALYSIS

        st.subheader("Category-wise Expenses")

        category_data = get_category_analysis(df)

        col1, col2 = st.columns(2)

        with col1:

            fig, ax = plt.subplots()

            category_data.plot(
                kind="bar",
                ax=ax
            )

            ax.set_xlabel("Category")
            ax.set_ylabel("Amount (₹)")
            ax.set_title("Category-wise Spending")

            st.pyplot(fig)

            plt.close(fig)

        with col2:

            fig, ax = plt.subplots()

            category_data.plot(
                kind="pie",
                autopct="%1.1f%%",
                ax=ax
            )

            ax.set_ylabel("")
            ax.set_title("Expense Distribution")

            st.pyplot(fig)

            plt.close(fig)

        st.divider()

        # MONTHLY ANALYSIS

        st.subheader("Monthly Expense Analysis")

        monthly_data = get_monthly_analysis(df)

        fig, ax = plt.subplots()

        monthly_data.plot(
            kind="line",
            marker="o",
            ax=ax
        )

        ax.set_xlabel("Month")
        ax.set_ylabel("Amount (₹)")
        ax.set_title("Monthly Spending Trend")

        st.pyplot(fig)

        plt.close(fig)

        st.divider()

        # ALL EXPENSES

        st.subheader("All Expenses")

        display_df = df.copy()

        display_df["date"] = display_df["date"].dt.strftime(
            "%Y-%m-%d"
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )


# ADD EXPENSE

elif page == "Add Expense":

    st.title("➕ Add New Expense")

    with st.form("expense_form"):

        title = st.text_input("Expense Title")

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=10.0
        )

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Education",
                "Entertainment",
                "Healthcare",
                "Bills",
                "Other"
            ]
        )

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        description = st.text_area("Description")

        submit = st.form_submit_button("Save Expense")

        if submit:

            expense = Expense(
                title,
                amount,
                category,
                expense_date.isoformat(),
                description
            )

            if expense.validate():

                details = expense.get_details()

                add_expense(
                    details["title"],
                    details["amount"],
                    details["category"],
                    details["date"],
                    details["description"]
                )

                st.success("Expense added successfully!")

                st.rerun()

            else:

                st.error(
                    "Please enter a valid title and amount greater than zero."
                )


# MANAGE EXPENSES

elif page == "Manage Expenses":

    st.title("📝 Manage Expenses")

    df = load_data()

    if df.empty:

        st.info("No expenses available.")

    else:

        st.subheader("Update or Delete Expense")

        expense_ids = df["id"].tolist()

        selected_id = st.selectbox(
            "Select Expense ID",
            expense_ids
        )

        selected = df[df["id"] == selected_id].iloc[0]

        with st.form("update_form"):

            new_title = st.text_input(
                "Title",
                value=selected["title"]
            )

            new_amount = st.number_input(
                "Amount",
                min_value=0.0,
                value=float(selected["amount"])
            )

            categories = [
                "Food",
                "Travel",
                "Shopping",
                "Education",
                "Entertainment",
                "Healthcare",
                "Bills",
                "Other"
            ]

            category_options = categories.copy()

            if selected["category"] not in category_options:
                category_options.append(selected["category"])

            new_category = st.selectbox(
                "Category",
                category_options,
                index=category_options.index(selected["category"])
            )

            new_date = st.date_input(
                "Date",
                value=selected["date"].date()
            )

            new_description = st.text_area(
                "Description",
                value=selected["description"] or ""
            )

            update_button = st.form_submit_button("Update Expense")

            if update_button:

                updated = Expense(
                    new_title,
                    new_amount,
                    new_category,
                    new_date.isoformat(),
                    new_description
                )

                if updated.validate():

                    details = updated.get_details()

                    update_expense(
                        selected_id,
                        details["title"],
                        details["amount"],
                        details["category"],
                        details["date"],
                        details["description"]
                    )

                    st.success("Expense updated successfully!")

                    st.rerun()

                else:

                    st.error("Please enter valid expense details.")

        st.divider()

        st.subheader("Delete Expense")

        if st.button("Delete Selected Expense", type="primary"):

            delete_expense(selected_id)

            st.success("Expense deleted successfully!")

            st.rerun()
