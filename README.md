# AI Financial Coach with Google ADK

A comprehensive financial advisory application built with Google's Agent Development Kit (ADK) and Gemini AI, structured as multiple specialized agents working together to provide personalized financial guidance.

## Project Structure

```
.
├── app.py                    # Main Streamlit application entry point
├── config.py                 # Configuration and constants
├── models.py                 # Pydantic models for data validation
├── finance_system.py         # Core agent orchestration system
├── utils.py                  # Utility functions (CSV parsing, validation, data preparation)
├── display.py                # Streamlit UI display components
├── requirements.txt          # Python dependencies
├── .env.example              # Example environment variables
├── .gitignore               # Git ignore patterns
└── README.md                # This file
```

## Module Descriptions

### `app.py` - Main Application
The main Streamlit application that orchestrates the user interface. Handles:
- User input collection (income, expenses, debts)
- CSV file upload and validation
- Triggering financial analysis
- Displaying results in organized tabs

**Key Functions:**
- `main()` - Main Streamlit application entry point

### `config.py` - Configuration
Centralized configuration management including:
- API keys and environment setup
- App name and user constants
- CSV validation parameters
- Expense categories
- UI page configuration

### `models.py` - Data Models
Pydantic models for type-safe data validation:
- `SpendingCategory` - Expense categories
- `BudgetAnalysis` - Full budget analysis output
- `SavingsStrategy` - Savings recommendations
- `Debt`, `DebtReduction` - Debt management models
- And more specialized models for each financial component

### `finance_system.py` - Agent System
Core orchestration of multiple AI agents:
- `FinanceAdvisorSystem` - Manages three specialized agents
  - `BudgetAnalysisAgent` - Analyzes spending patterns
  - `SavingsStrategyAgent` - Creates savings plans
  - `DebtReductionAgent` - Develops debt payoff strategies

**Key Methods:**
- `analyze_finances()` - Runs complete financial analysis pipeline
- `_preprocess_transactions()` - Processes transaction data
- `_create_default_results()` - Fallback results generation

### `utils.py` - Utility Functions
Helper functions for data processing:
- `parse_json_safely()` - Safe JSON parsing
- `parse_csv_transactions()` - CSV file parsing
- `validate_csv_format()` - CSV validation
- `prepare_financial_data()` - Data preparation for analysis

### `display.py` - UI Components
Streamlit UI display functions:
- `display_budget_analysis()` - Shows budget breakdown and recommendations
- `display_savings_strategy()` - Shows savings recommendations
- `display_debt_reduction()` - Shows debt payoff plans
- `display_csv_preview()` - Shows CSV data preview
- `display_sidebar()` - Sidebar with setup info
- `display_about_section()` - Application information

## Installation

### Prerequisites
- Python 3.8+
- Google API key with Gemini access

### Setup Steps

1. **Clone or download the project**
```bash
cd your-project-directory
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Create .env file
echo "GOOGLE_API_KEY=your_api_key_here" > .env
```

5. **Run the application**
```bash
streamlit run app.py
```

## Usage

1. **Enter Financial Information**
   - Input monthly income and number of dependants
   - Upload expense data via CSV or enter manually
   - Add debt information (optional)

2. **CSV Format** (if uploading)
   - Date (YYYY-MM-DD)
   - Category
   - Amount

3. **Click Analyze** to get comprehensive financial recommendations from three specialized agents

4. **Review Results**
   - Budget Analysis: Spending breakdown and recommendations
   - Savings Strategy: Emergency fund and savings plans
   - Debt Reduction: Payoff strategies (Avalanche & Snowball methods)

## Environment Variables

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

## Dependencies

- **streamlit** - Web UI framework
- **pandas** - Data manipulation
- **plotly** - Interactive visualizations
- **pydantic** - Data validation
- **python-dotenv** - Environment variable management
- **google-genai** - Google Gemini API
- **google-adk** - Agent Development Kit

## Agent Architecture

The system uses three specialized agents working in sequence:

1. **Budget Analysis Agent**
   - Analyzes all financial transactions
   - Categorizes spending patterns
   - Identifies reduction opportunities

2. **Savings Strategy Agent**
   - Reviews budget analysis results
   - Creates personalized savings plans
   - Recommends emergency fund size
   - Suggests automation techniques

3. **Debt Reduction Agent**
   - Reviews both previous analyses
   - Compares payoff methods (Avalanche vs Snowball)
   - Calculates optimal repayment strategies

## Features

✅ Multiple specialized AI agents for different financial aspects  
✅ CSV transaction import with validation  
✅ Manual expense entry with predefined categories  
✅ Debt payoff strategy comparison  
✅ Emergency fund recommendations  
✅ Interactive visualizations with Plotly  
✅ Responsive Streamlit UI  
✅ Clean, modular code structure  
✅ Type-safe data models with Pydantic  

## Privacy & Security

- All data is processed locally
- No financial information is stored on servers
- Secure communication with Google services
- No data persistence between sessions

## Troubleshooting

**API Key Error**
- Ensure `GOOGLE_API_KEY` is set in `.env`
- Verify key has Gemini API access

**CSV Upload Fails**
- Check CSV format has required columns: Date, Category, Amount
- Ensure dates are in YYYY-MM-DD format
- Verify amounts are numeric values

**Agent Errors**
- Check internet connection for API calls
- Verify sufficient API quota
- Review agent prompts in `finance_system.py`

## Future Enhancements

- [ ] Portfolio analysis
- [ ] Investment recommendations
- [ ] Tax optimization strategies
- [ ] Recurring transaction detection
- [ ] Multi-year trend analysis
- [ ] Export reports (PDF, Excel)
- [ ] User accounts and data persistence

## Support

For issues or questions:
- Check documentation
- Review agent instructions in `finance_system.py`
- Verify environment setup

## License

This project is provided as-is for educational and personal use.

## Author

Built with Google ADK and Gemini AI

---

**Note:** This application requires active Google API access. Ensure your API key is valid and has sufficient quota for your usage.
