"""
Utility functions for AI Financial Coach application
"""

import json
import csv
import logging
from typing import Any, Dict, List, Tuple
from io import StringIO

import pandas as pd

from config import CSV_REQUIRED_COLUMNS, CSV_DATE_FORMAT

logger = logging.getLogger(__name__)


def parse_json_safely(data: str, default_value: Any = None) -> Any:
    """
    Safely parse JSON data with error handling
    
    Args:
        data: JSON string to parse
        default_value: Default value if parsing fails
        
    Returns:
        Parsed JSON object or default value
    """
    try:
        return json.loads(data) if isinstance(data, str) else data
    except json.JSONDecodeError:
        logger.warning("Failed to parse JSON data")
        return default_value


def parse_csv_transactions(file_content: bytes) -> Dict[str, Any]:
    """
    Parse CSV file content into a list of transactions
    
    Args:
        file_content: Raw bytes from uploaded CSV file
        
    Returns:
        Dictionary containing transactions and category totals
        
    Raises:
        ValueError: If CSV format is invalid or parsing fails
    """
    try:
        # Read CSV content
        df = pd.read_csv(StringIO(file_content.decode('utf-8')))
        
        # Validate required columns
        missing_columns = [col for col in CSV_REQUIRED_COLUMNS if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
        
        # Convert date strings to datetime and then to string format YYYY-MM-DD
        df['Date'] = pd.to_datetime(df['Date']).dt.strftime(CSV_DATE_FORMAT)
        
        # Convert amount strings to float, handling currency symbols and commas
        df['Amount'] = df['Amount'].replace('[\$,]', '', regex=True).astype(float)
        
        # Group by category and calculate totals
        category_totals = df.groupby('Category')['Amount'].sum().reset_index()
        
        # Convert to list of dictionaries
        transactions = df.to_dict('records')
        
        return {
            'transactions': transactions,
            'category_totals': category_totals.to_dict('records')
        }
    except Exception as e:
        raise ValueError(f"Error parsing CSV file: {str(e)}")


def validate_csv_format(file) -> Tuple[bool, str]:
    """
    Validate CSV file format and content
    
    Args:
        file: Uploaded file object
        
    Returns:
        Tuple of (is_valid, message)
    """
    try:
        content = file.read().decode('utf-8')
        dialect = csv.Sniffer().sniff(content)
        has_header = csv.Sniffer().has_header(content)
        file.seek(0)  # Reset file pointer
        
        if not has_header:
            return False, "CSV file must have headers"
            
        df = pd.read_csv(StringIO(content))
        
        # Check for required columns
        missing_columns = [col for col in CSV_REQUIRED_COLUMNS if col not in df.columns]
        if missing_columns:
            return False, f"Missing required columns: {', '.join(missing_columns)}"
            
        # Validate date format
        try:
            pd.to_datetime(df['Date'])
        except Exception:
            return False, "Invalid date format in Date column"
            
        # Validate amount format
        try:
            df['Amount'].replace('[\$,]', '', regex=True).astype(float)
        except Exception:
            return False, "Invalid amount format in Amount column"
            
        return True, "CSV format is valid"
    except Exception as e:
        return False, f"Invalid CSV format: {str(e)}"


def prepare_financial_data(
    monthly_income: float,
    dependants: int,
    transactions_df: pd.DataFrame = None,
    manual_expenses: Dict[str, float] = None,
    debts: List[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Prepare financial data for analysis
    
    Args:
        monthly_income: Monthly income amount
        dependants: Number of dependants
        transactions_df: DataFrame of transactions (optional)
        manual_expenses: Dictionary of manual expenses (optional)
        debts: List of debt dictionaries (optional)
        
    Returns:
        Dictionary formatted for finance system
    """
    return {
        "monthly_income": monthly_income,
        "dependants": dependants,
        "transactions": transactions_df.to_dict('records') if transactions_df is not None else None,
        "manual_expenses": manual_expenses if manual_expenses else None,
        "debts": debts if debts else []
    }
