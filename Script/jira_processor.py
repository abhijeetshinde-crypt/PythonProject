# Script/jira_processor.py
from Script.jira_data_service import JiraDataService
from Utility.logging_config import setup_logger
import json
import os  # <--- ADDED: Needed for file path operations

logger = setup_logger(__name__)


def process_and_display_issue_details(jira_service_client, issue_key, ac_field_id):
    """
    Fetches issue data, converts it to a structured JSON string, and prints/saves the result.
    """
    if not jira_service_client.is_connected():
        logger.error("Cannot proceed: JiraClient is not connected.")
        return

    # --- 1. Fetch Data using Data Service ---
    try:
        data_fetcher = JiraDataService(jira_service_client)
    except ConnectionError as e:
        logger.error(f"Initialization Error during data fetch: {e}")
        return

    # Call the data retrieval method (returns a Python dictionary)
    details = data_fetcher.get_user_story_details(issue_key, ac_field_id)

    if not details:
        logger.warning(f"Failed to retrieve details for {issue_key}. Cannot display data.")
        return

    # --- 2. JSON CONVERSION and Logging ---
    try:
        # Convert the Python dictionary 'details' into a human-readable JSON formatted string
        json_output = json.dumps(
            details,
            indent=4,
            sort_keys=False
        )
        logger.info(f"Successfully fetched and converted data for {issue_key} to JSON.")

    except TypeError as e:
        logger.error(f"Failed to convert data to JSON: {e}")
        return

    # --- 3. Save Data to File ---
    saved_path = save_data_to_file(issue_key, json_output)

    # --- 4. Display Results ---
    print("\n=======================================================")
    print(f"       ✅ FETCHED ISSUE DETAILS (JSON FORMAT) FOR {issue_key}")
    print("=======================================================")
    print(json_output)
    print("=======================================================")
    if saved_path:
        print(f"*** Data saved successfully to: {saved_path} ***")

def save_data_to_file(issue_key, data_content):
    """
    Saves the JSON formatted string content to a file in the logs directory.

    Args:
        issue_key (str): The Jira issue key used to name the file.
        data_content (str): The JSON string to be written to the file.
    """
    LOG_FOLDER = 'logs'
    # Filename will be like 'JIRA-123_data.json'
    FILE_NAME = f"{issue_key}_data.json"
    FILE_PATH = os.path.join(LOG_FOLDER, FILE_NAME)

    # Ensure the logs folder exists (This should be done by logging_config,
    # but we add a check here for robustness if logs folder is missing)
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

