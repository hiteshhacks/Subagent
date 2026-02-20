import asyncio
import logging
import streamlit as st
import pandas as pd

from config import GEMINI_API_KEY, EXPENSE_CATEGORIES, MAX_DEBTS
from finance_system import FinanceAdvisorSystem
from utils import validate_csv_format, parse_csv_transactions, prepare_financial_data
from display import display_budget_analysis, display_savings_strategy, display_debt_reduction

from finvise_ui import *

logging.basicConfig(level=logging.INFO)

# ---------------- SESSION STATE ----------------
if "step" not in st.session_state:
    st.session_state.step = 1

if "transactions_df" not in st.session_state:
    st.session_state.transactions_df = None

if "manual_expenses" not in st.session_state:
    st.session_state.manual_expenses = {}

if "debts" not in st.session_state:
    st.session_state.debts = []


def main():

    apply_global_style()
    app_header()
    uploaded_file = sidebar()

    if not GEMINI_API_KEY:
        st.error("GOOGLE_API_KEY missing")
        return

    stepper(st.session_state.step)

    # ---------------- STEP 1 PROFILE ----------------
    if st.session_state.step == 1:

        start_card("Financial Profile", "Basic income details")

        monthly_income = st.number_input("Monthly Income ($)", 0.0, step=100.0, value=3000.0)
        dependants = st.number_input("Dependants", 0, step=1, value=0)

        if st.button("Continue →"):
            st.session_state.monthly_income = monthly_income
            st.session_state.dependants = dependants
            st.session_state.step = 2
            st.rerun()

        end_card()

    # ---------------- STEP 2 EXPENSES ----------------
    elif st.session_state.step == 2:

        start_card("Expenses", "Upload CSV or enter manually")

        method = st.radio("Choose method", ["Upload CSV", "Manual Entry"])

        if method == "Upload CSV" and uploaded_file:
            valid, msg = validate_csv_format(uploaded_file)
            if valid:
                uploaded_file.seek(0)
                parsed = parse_csv_transactions(uploaded_file.read())
                df = pd.DataFrame(parsed["transactions"])
                st.session_state.transactions_df = df
                st.success("Transactions loaded")

        if method == "Manual Entry":
            manual = {}
            cols = st.columns(3)
            for i, (emj, cat) in enumerate(EXPENSE_CATEGORIES):
                with cols[i % 3]:
                    manual[cat] = st.number_input(emj, 0.0, step=50.0)
            st.session_state.manual_expenses = manual

        if st.button("Continue →"):
            st.session_state.step = 3
            st.rerun()

        end_card()

    # ---------------- STEP 3 DEBTS ----------------
    elif st.session_state.step == 3:

        start_card("Debts", "Add liabilities")

        num = st.number_input("Number of Debts", 0, MAX_DEBTS, 0)
        debts = []

        for i in range(num):
            st.markdown(f"**Debt {i+1}**")
            name = st.text_input("Name", f"Debt {i+1}", key=f"name{i}")
            amount = st.number_input("Amount", min_value=0.01, step=100.0, value=1000.0, key=f"amt{i}")
            rate = st.number_input("Interest Rate (%)", min_value=0.0, max_value=100.0, step=0.1, value=5.0, key=f"rate{i}")
            pay = st.number_input("Minimum Payment", min_value=0.0, step=10.0, value=50.0, key=f"pay{i}")

            debts.append({"name":name,"amount":amount,"interest_rate":rate,"min_payment":pay})

        st.session_state.debts = debts

        if st.button("Analyze Finances →"):
            st.session_state.step = 4
            st.rerun()

        end_card()

    # ---------------- STEP 4 ANALYSIS ----------------
    elif st.session_state.step == 4:

        start_card("AI Financial Analysis", "Your personalized insights")

        financial_data = prepare_financial_data(
            monthly_income=st.session_state.monthly_income,
            dependants=st.session_state.dependants,
            transactions_df=st.session_state.transactions_df,
            manual_expenses=st.session_state.manual_expenses,
            debts=st.session_state.debts
        )

        system = FinanceAdvisorSystem()

        with st.spinner("Finvise AI analyzing your finances..."):
            results = asyncio.run(system.analyze_finances(financial_data))

        tabs = st.tabs(["Budget", "Savings", "Debt"])

        with tabs[0]:
            if results.get("budget_analysis"):
                display_budget_analysis(results["budget_analysis"])
            else:
                empty_state()

        with tabs[1]:
            if results.get("savings_strategy"):
                display_savings_strategy(results["savings_strategy"])
            else:
                empty_state()

        with tabs[2]:
            if results.get("debt_reduction"):
                display_debt_reduction(results["debt_reduction"])
            else:
                empty_state()

        end_card()


if __name__ == "__main__":
    main()