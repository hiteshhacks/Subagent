# """
# Main Streamlit Application - AI Financial Coach with Google ADK
# """

# import asyncio
# import logging

# import streamlit as st
# import pandas as pd

# from config import GEMINI_API_KEY, PAGE_CONFIG, EXPENSE_CATEGORIES, MAX_DEBTS
# from finance_system import FinanceAdvisorSystem
# from utils import (
#     validate_csv_format, parse_csv_transactions, prepare_financial_data
# )
# from display import (
#     display_budget_analysis, display_savings_strategy, display_debt_reduction,
#     display_csv_preview, display_sidebar, display_about_section
# )

# # Configure logging
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)


# def main():
#     """Main Streamlit application"""
#     # Configure page
#     st.set_page_config(**PAGE_CONFIG)
    
#     # Display sidebar
#     display_sidebar()
    
#     # Check API key
#     if not GEMINI_API_KEY:
#         st.error("🔑 GOOGLE_API_KEY not found in environment variables. Please add it to your .env file.")
#         return
    
#     # Main content
#     st.title("📊 AI Financial Coach with Google ADK")
#     st.caption("Powered by Google's Agent Development Kit (ADK) and Gemini AI")
#     st.info("This tool analyzes your financial data and provides tailored recommendations for budgeting, savings, and debt management using multiple specialized AI agents.")
#     st.divider()
    
#     # Create tabs
#     input_tab, about_tab = st.tabs(["💼 Financial Information", "ℹ️ About"])
    
#     with input_tab:
#         st.header("Enter Your Financial Information")
#         st.caption("All data is processed locally and not stored anywhere.")
        
#         # Income and Dependants section
#         with st.container():
#             st.subheader("💰 Income & Household")
#             income_col, dependants_col = st.columns([2, 1])
#             with income_col:
#                 monthly_income = st.number_input(
#                     "Monthly Income ($)",
#                     min_value=0.0,
#                     step=100.0,
#                     value=3000.0,
#                     key="income",
#                     help="Enter your total monthly income after taxes"
#                 )
#             with dependants_col:
#                 dependants = st.number_input(
#                     "Number of Dependants",
#                     min_value=0,
#                     step=1,
#                     value=0,
#                     key="dependants",
#                     help="Include all dependants in your household"
#                 )
        
#         st.divider()
        
#         # Expenses section
#         with st.container():
#             st.subheader("💳 Expenses")
#             expense_option = st.radio(
#                 "How would you like to enter your expenses?",
#                 ("📤 Upload CSV Transactions", "✍️ Enter Manually"),
#                 key="expense_option",
#                 horizontal=True
#             )
            
#             transaction_file = None
#             manual_expenses = {}
#             use_manual_expenses = False
#             transactions_df = None

#             if expense_option == "📤 Upload CSV Transactions":
#                 col1, col2 = st.columns([2, 1])
#                 with col1:
#                     st.markdown("""
#                     #### Upload your transaction data
#                     Your CSV file should have these columns:
#                     - 📅 Date (YYYY-MM-DD)
#                     - 📝 Category
#                     - 💲 Amount
#                     """)
                    
#                     transaction_file = st.file_uploader(
#                         "Choose your CSV file",
#                         type=["csv"],
#                         key="transaction_file",
#                         help="Upload a CSV file containing your transactions"
#                     )
                
#                 if transaction_file is not None:
#                     is_valid, message = validate_csv_format(transaction_file)
                    
#                     if is_valid:
#                         try:
#                             transaction_file.seek(0)
#                             file_content = transaction_file.read()
#                             parsed_data = parse_csv_transactions(file_content)
#                             transactions_df = pd.DataFrame(parsed_data['transactions'])
#                             display_csv_preview(transactions_df)
#                             st.success("✅ Transaction file uploaded and validated successfully!")
#                         except Exception as e:
#                             st.error(f"❌ Error processing CSV file: {str(e)}")
#                             transactions_df = None
#                     else:
#                         st.error(message)
#                         transactions_df = None
#             else:
#                 use_manual_expenses = True
#                 st.markdown("#### Enter your monthly expenses by category")
                
#                 col1, col2, col3 = st.columns(3)
#                 cols = [col1, col2, col3]
                
#                 for i, (emoji_cat, cat) in enumerate(EXPENSE_CATEGORIES):
#                     with cols[i % 3]:
#                         manual_expenses[cat] = st.number_input(
#                             emoji_cat,
#                             min_value=0.0,
#                             step=50.0,
#                             value=0.0,
#                             key=f"manual_{cat}",
#                             help=f"Enter your monthly {cat.lower()} expenses"
#                         )
                
#                 if manual_expenses and any(manual_expenses.values()):
#                     st.markdown("#### 📊 Summary of Entered Expenses")
#                     manual_df_disp = pd.DataFrame({
#                         'Category': list(manual_expenses.keys()),
#                         'Amount': list(manual_expenses.values())
#                     })
#                     manual_df_disp = manual_df_disp[manual_df_disp['Amount'] > 0]
#                     if not manual_df_disp.empty:
#                         col1, col2 = st.columns([2, 1])
#                         with col1:
#                             st.dataframe(
#                                 manual_df_disp,
#                                 column_config={
#                                     "Category": "Category",
#                                     "Amount": st.column_config.NumberColumn(
#                                         "Amount",
#                                         format="$%.2f"
#                                     )
#                                 },
#                                 hide_index=True,
#                                 use_container_width=True
#                             )
#                         with col2:
#                             st.metric(
#                                 "Total Monthly Expenses",
#                                 f"${manual_df_disp['Amount'].sum():,.2f}"
#                             )
        
#         st.divider()
        
#         # Debt Information section
#         with st.container():
#             st.subheader("🏦 Debt Information")
#             st.info("Enter your debts to get personalized payoff strategies using both avalanche and snowball methods.")
            
#             num_debts = st.number_input(
#                 "How many debts do you have?",
#                 min_value=0,
#                 max_value=MAX_DEBTS,
#                 step=1,
#                 value=0,
#                 key="num_debts"
#             )
            
#             debts = []
#             if num_debts > 0:
#                 cols = st.columns(min(num_debts, 3))
#                 for i in range(num_debts):
#                     col_idx = i % 3
#                     with cols[col_idx]:
#                         st.markdown(f"##### Debt #{i+1}")
#                         debt_name = st.text_input(
#                             "Name",
#                             value=f"Debt {i+1}",
#                             key=f"debt_name_{i}",
#                             help="Enter a name for this debt (e.g., Credit Card, Student Loan)"
#                         )
#                         debt_amount = st.number_input(
#                             "Amount ($)",
#                             min_value=0.01,
#                             step=100.0,
#                             value=1000.0,
#                             key=f"debt_amount_{i}",
#                             help="Enter the current balance of this debt"
#                         )
#                         interest_rate = st.number_input(
#                             "Interest Rate (%)",
#                             min_value=0.0,
#                             max_value=100.0,
#                             step=0.1,
#                             value=5.0,
#                             key=f"debt_rate_{i}",
#                             help="Enter the annual interest rate"
#                         )
#                         min_payment = st.number_input(
#                             "Minimum Payment ($)",
#                             min_value=0.0,
#                             step=10.0,
#                             value=50.0,
#                             key=f"debt_min_payment_{i}",
#                             help="Enter the minimum monthly payment required"
#                         )
                        
#                         debts.append({
#                             "name": debt_name,
#                             "amount": debt_amount,
#                             "interest_rate": interest_rate,
#                             "min_payment": min_payment
#                         })
                        
#                         if col_idx == 2 or i == num_debts - 1:
#                             st.markdown("---")
        
#         st.divider()
        
#         # Analysis button
#         col1, col2, col3 = st.columns([1, 2, 1])
#         with col2:
#             analyze_button = st.button(
#                 "🔄 Analyze My Finances",
#                 key="analyze_button",
#                 use_container_width=True,
#                 help="Click to get your personalized financial analysis"
#             )
        
#         if analyze_button:
#             # Validate inputs
#             if expense_option == "📤 Upload CSV Transactions" and transactions_df is None:
#                 st.error("Please upload a valid transaction CSV file or choose manual entry.")
#                 return
#             if use_manual_expenses and (not manual_expenses or not any(manual_expenses.values())):
#                 st.warning("No manual expenses entered. Analysis might be limited.")

#             # Display results header
#             st.header("Financial Analysis Results")
#             with st.spinner("🤖 AI agents are analyzing your financial data..."):
#                 # Prepare financial data
#                 financial_data = prepare_financial_data(
#                     monthly_income=monthly_income,
#                     dependants=dependants,
#                     transactions_df=transactions_df,
#                     manual_expenses=manual_expenses if use_manual_expenses else None,
#                     debts=debts
#                 )
                
#                 finance_system = FinanceAdvisorSystem()
                
#                 try:
#                     # Run analysis
#                     results = asyncio.run(finance_system.analyze_finances(financial_data))
                    
#                     # Display results in tabs
#                     tabs = st.tabs(["💰 Budget Analysis", "📈 Savings Strategy", "💳 Debt Reduction"])
                    
#                     with tabs[0]:
#                         st.subheader("Budget Analysis")
#                         if "budget_analysis" in results and results["budget_analysis"]:
#                             display_budget_analysis(results["budget_analysis"])
#                         else:
#                             st.write("No budget analysis available.")
                    
#                     with tabs[1]:
#                         st.subheader("Savings Strategy")
#                         if "savings_strategy" in results and results["savings_strategy"]:
#                             display_savings_strategy(results["savings_strategy"])
#                         else:
#                             st.write("No savings strategy available.")
                    
#                     with tabs[2]:
#                         st.subheader("Debt Reduction Plan")
#                         if "debt_reduction" in results and results["debt_reduction"]:
#                             display_debt_reduction(results["debt_reduction"])
#                         else:
#                             st.write("No debt reduction plan available.")
#                 except Exception as e:
#                     st.error(f"An error occurred during analysis: {str(e)}")
#                     logger.exception("Analysis error")
    
#     with about_tab:
#         display_about_section()


# if __name__ == "__main__":
#     main()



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