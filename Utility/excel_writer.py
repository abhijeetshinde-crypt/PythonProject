# Utility/excel_writer.py

import os
import pandas as pd
from io import StringIO
from Utility.logging_config import setup_logger

logger = setup_logger(__name__)


def create_test_case_excel(issue_key, markdown_table_string, file_path):
    """
    Parses a Markdown table string using the robust pandas library and writes
    the contents directly to an XLSX file.
    """
    try:
        logger.info("Attempting to parse Markdown output using pandas...")

        # 1. Clean the input string to isolate the table content
        clean_string = markdown_table_string.strip()

        # Remove common code fences (```markdown, ```)
        if clean_string.startswith('```'):
            clean_string = clean_string.split('\n', 1)[1]
        if clean_string.endswith('```'):
            clean_string = clean_string.rsplit('\n', 1)[0]

        # Remove the separator line (the line containing ---|---|---)
        lines = clean_string.split('\n')
        lines_to_keep = []
        for line in lines:
            # Keep only header and data rows (lines containing '|' but not mainly '-')
            if '|' in line and not all(c in ' -|' for c in line.strip()):
                lines_to_keep.append(line)

        # Reconstruct the string without the separator line
        clean_string = '\n'.join(lines_to_keep)

        # 2. Use StringIO to treat the string as a file
        data = StringIO(clean_string)

        # 3. Read data into a pandas DataFrame
        # Use the pipe '|' as the separator.
        df = pd.read_csv(
            data,
            sep='|',
            skipinitialspace=True,
            engine='python'  # Python engine is often better for complex separators
        )

        # Drop the first column (which is usually empty due to leading '|')
        if df.columns.size > 0:
            df = df.iloc[:, 1:]
            # Drop the last column (which is usually empty due to trailing '|')
        if df.columns.size > 0:
            df = df.iloc[:, :-1]

        # Clean whitespace from column names and all cell values
        df.columns = df.columns.str.strip()
        df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

        if df.empty or df.columns.empty:
            logger.error("Pandas DataFrame is empty after parsing. Check input format.")
            return False

        # 4. Write DataFrame to Excel
        xlsx_path_clean = file_path  # File path is already defined in the caller
        with pd.ExcelWriter(xlsx_path_clean, engine='xlsxwriter') as writer:
            # Truncate sheet name to 31 chars (Excel limit)
            sheet_name = issue_key[:31]
            df.to_excel(writer, sheet_name=sheet_name, index=False)

        logger.info(f"Test cases successfully saved to XLSX file via Pandas: {file_path}")
        return True

    except Exception as e:
        logger.error(f"FATAL: Unhandled error creating Excel file at {file_path}. Error: {e}")
        return False