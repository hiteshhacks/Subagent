"""
Configuration and constants for AI Financial Coach application
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

# App Configuration
APP_NAME = "finance_advisor"
USER_ID = "default_user"

# Model Configuration
MODEL_NAME = "gemini-2.5-flash"

# CSV Configuration
CSV_REQUIRED_COLUMNS = ['Date', 'Category', 'Amount']
CSV_DATE_FORMAT = '%Y-%m-%d'

# Expense Categories
EXPENSE_CATEGORIES = [
    ("🏠 Housing", "Housing"),
    ("🔌 Utilities", "Utilities"),
    ("🍽️ Food", "Food"),
    ("🚗 Transportation", "Transportation"),
    ("🏥 Healthcare", "Healthcare"),
    ("🎭 Entertainment", "Entertainment"),
    ("👤 Personal", "Personal"),
    ("💰 Savings", "Savings"),
    ("📦 Other", "Other")
]

# UI Configuration
PAGE_CONFIG = {
    "page_title": "AI Financial Coach with Google ADK",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Debt Configuration
MAX_DEBTS = 10
