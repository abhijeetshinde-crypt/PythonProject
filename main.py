# main_script.py

from Script.jira_client import JiraClient
from Script.jira_processor import process_and_display_issue_details
import sys
from Utility.logging_config import setup_logger  # Import from Utility

# Initialize the logger for the main script
logger = setup_logger(__name__)

# --- CONFIGURATION VARIABLES ---
# 1. Use an issue that is confirmed to have Acceptance Criteria filled out.
TARGET_ISSUE_KEY = 'DSRE-789'
# 2. Define the keyword used in the AC field name in Jira for automated discovery.
AC_FIELD_KEYWORD = 'Acceptance Criteria'


# -----------------------------

def main():
    logger.info("Starting Jira Automation Script.")

    # Initialize the Jira Client Service Object
    jira_service = JiraClient()

    if not jira_service.is_connected():
        # The specific error was already logged cleanly by JiraClient
        logger.error("Script failed to initialize connection. Exiting.")
        sys.exit(1)

    # --- 1. Automated Discovery of AC Field ID ---
    logger.info(f"Starting Automated Field ID Discovery for keyword: {AC_FIELD_KEYWORD}")
    #AC_FIELD_ID = jira_service.discover_custom_field_id(TARGET_ISSUE_KEY, AC_FIELD_KEYWORD)

    # if not AC_FIELD_ID:
    #     logger.error("Fatal: Could not determine Acceptance Criteria field ID. Cannot proceed.")
    #     sys.exit(1)

    # --- 2. Process and Display Data ---
    AC_FIELD_ID=None
    process_and_display_issue_details(jira_service, TARGET_ISSUE_KEY, AC_FIELD_ID)

    logger.info("Script Finished Successfully.")


if __name__ == "__main__":
    main()