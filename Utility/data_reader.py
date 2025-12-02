# Utility/data_reader.py

import pandas as pd
import os
from Utility.logging_config import setup_logger

logger = setup_logger(__name__)

def get_issue_keys_from_excel(file_path, column_name='Issue Key'):
    """
    Reads a list of issue keys from a specified Excel file and column.

    Args:
        file_path (str): The path to the Excel file.
        column_name (str): The name of the column containing the Jira keys.

    Returns:
        list: A list of Jira issue key strings.
    """
    if not os.path.exists(file_path):
        logger.error(f"Excel file not found at: {file_path}")
        return []

    try:
        # Read the Excel file (Pandas automatically reads the first sheet by default)
        df = pd.read_excel(file_path)

        if column_name not in df.columns:
            logger.error(f"Column '{column_name}' not found in the Excel file.")
            logger.error(f"Available columns: {list(df.columns)}")
            return []

        # Extract the column data, drop any NaN (blank) values, and convert to a list
        issue_keys = df[column_name].dropna().astype(str).tolist()
        logger.info(f"Successfully loaded {len(issue_keys)} issue keys from {file_path}.")
        return issue_keys

    except Exception as e:
        logger.error(f"Error reading Excel file: {e}")
        return []