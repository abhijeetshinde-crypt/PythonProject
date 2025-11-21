# Script/jira_processor.py
from Script.jira_data_service import JiraDataService
from Utility.logging_config import setup_logger  # Import from Utility

logger = setup_logger(__name__)


def process_and_display_issue_details(jira_service_client, issue_key, ac_field_id):
    """
    Fetches issue data and prints the structured details.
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

    # Call the data retrieval method
    details = data_fetcher.get_user_story_details(issue_key, ac_field_id)

    if not details:
        logger.warning(f"Failed to retrieve details for {issue_key}. Cannot display data.")
        return

    logger.info(f"Successfully fetched data for {issue_key}. Displaying results.")

    # --- 2. Display Results ---
    print("\n=======================================================")
    print(f"       ✅ FETCHED ISSUE DETAILS FOR {issue_key}")
    print("=======================================================")
    print(f"**SUMMARY:** {details['summary']}")
    print("---")
    print(f"**DESCRIPTION:**\n{details['description']}")
    print("---")
    print(f"**ACCEPTANCE CRITERIA:**\n{details['acceptance_criteria']}")
    print("=======================================================")