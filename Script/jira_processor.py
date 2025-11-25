# Script/jira_processor.py
from Script.jira_data_service import JiraDataService
from Utility.logging_config import setup_logger
from Utility.gemini_service import GeminiService
from Utility.excel_writer import create_test_case_excel  # <--- NEW IMPORT
import json
import os

logger = setup_logger(__name__)


# [save_data_to_file function remains here, unchanged]
def save_data_to_file(issue_key, data_content):
    # ... (function body remains the same) ...
    LOG_FOLDER = 'logs'
    # Filename will be like 'JIRA-123_data.json'
    FILE_NAME = f"{issue_key}_data.json"
    FILE_PATH = os.path.join(LOG_FOLDER, FILE_NAME)

    if not os.path.exists(LOG_FOLDER):
        os.makedirs(LOG_FOLDER)
        logger.info(f"Created directory: {LOG_FOLDER} for data output.")

    try:
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            f.write(data_content)

        logger.info(f"Successfully saved data to file: {FILE_PATH}")
        return FILE_PATH
    except Exception as e:
        logger.error(f"Failed to write data to file {FILE_PATH}: {e}")
        return None


# ----------------------------------------------------------------------


def process_and_display_issue_details(jira_service_client, issue_key, ac_field_id):
    """
    Fetches issue data, saves the JSON output, runs Gemini for test cases,
    and saves the results to an XLSX file.
    """
    if not jira_service_client.is_connected():
        logger.error("Cannot proceed: JiraClient is not connected.")
        return

    # --- 1. Fetch Data ---
    try:
        data_fetcher = JiraDataService(jira_service_client)
    except ConnectionError as e:
        logger.error(f"Initialization Error during data fetch: {e}")
        return

    details = data_fetcher.get_user_story_details(issue_key, ac_field_id)

    if not details:
        logger.warning(f"Failed to retrieve details for {issue_key}. Cannot proceed.")
        return

    # --- 2. JSON CONVERSION and File Saving (Jira Data) ---
    try:
        json_output = json.dumps(details, indent=4, sort_keys=False)
        logger.info(f"Successfully fetched and converted data for {issue_key} to JSON.")
    except TypeError as e:
        logger.error(f"Failed to convert data to JSON: {e}")
        return

    saved_json_path = save_data_to_file(issue_key, json_output)

    # --- 3. RUN GEMINI SERVICE ---
    gemini_service = GeminiService()
    markdown_table_output = gemini_service.generate_test_cases(
        summary=details['summary'],
        description=details['description'],
        acceptance_criteria=None,
        issue_key=issue_key
    )

    # --- 4. CREATE XLSX FILE ---
    xlsx_file_name = f"{issue_key}_TestCases.xlsx"
    xlsx_path = os.path.join('logs', xlsx_file_name)

    success = create_test_case_excel(issue_key, markdown_table_output, xlsx_path)

    # --- 5. Display Results and Confirmation ---
    print("\n=======================================================")
    print(f"       ✅ FETCHED ISSUE DATA (Saved to {os.path.basename(saved_json_path)})")
    print("=======================================================")
    print(json_output)
    print("=======================================================")

    print(f"\n=======================================================")
    print(f"    🤖 AI-GENERATED TEST CASES FOR {issue_key}")
    print("=======================================================")

    if success:
        print(f"*** SUCCESSFULLY CREATED EXCEL FILE: {xlsx_path} ***")
        print("Please check your 'logs/' folder.")
    else:
        print("Failed to parse and create the Excel file. Printing raw output:")
        print(markdown_table_output)

    print("=======================================================")