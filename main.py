# main_script.py

from Script.jira_client import JiraClient
from Script.jira_processor import process_and_display_issue_details
from Utility.logging_config import setup_logger
from Utility.data_reader import get_issue_keys_from_excel
import sys
import os

# Initialize the logger for the main script
logger = setup_logger(__name__)

# --- GLOBAL CONFIGURATION ---
# The path has been updated to point to the new 'data' folder
EXCEL_FILE_PATH = os.path.join('data', 'issue_list.xlsx')
AC_FIELD_KEYWORD = 'Acceptance Criteria'


# ----------------------------

def main():
    logger.info("Starting Jira Automation Script.")

    # 1. READ ISSUE KEYS FROM EXCEL
    target_issues = get_issue_keys_from_excel(EXCEL_FILE_PATH)

    if not target_issues:
        logger.error("No issue keys loaded. Exiting script.")
        sys.exit(1)

    # 2. INITIALIZE JIRA CONNECTION (Only needs to be done once)
    jira_service = JiraClient()

    if not jira_service.is_connected():
        logger.error("Script failed to initialize connection. Exiting.")
        sys.exit(1)

    # 3. AUTOMATED DISCOVERY (Performed once with the first issue key)
    # first_issue_key = target_issues[0]
    # logger.info(f"Starting Automated Field ID Discovery using sample issue: {first_issue_key}")
    #AC_FIELD_ID = jira_service.discover_custom_field_id(first_issue_key, AC_FIELD_KEYWORD)

    # if not AC_FIELD_ID:
    #     logger.error("Fatal: Could not determine Acceptance Criteria field ID. Cannot proceed.")
    #     sys.exit(1)

    # 4. PROCESS ALL ISSUES
    AC_FIELD_ID=None
    for issue_key in target_issues:
        logger.info(f"\n--- PROCESSING NEW ISSUE: {issue_key} ---")

        # Call the processor function for each key
        process_and_display_issue_details(jira_service, issue_key, AC_FIELD_ID)

    logger.info("Script Finished Successfully, processed all issues.")


if __name__ == "__main__":
    main()