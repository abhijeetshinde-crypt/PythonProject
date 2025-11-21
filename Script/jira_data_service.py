# Script/jira_data_service.py

from Utility.logging_config import setup_logger  # Import from Utility

logger = setup_logger(__name__)


class JiraDataService:
    """
    A service class dedicated to fetching and structuring specific Jira data.
    """

    def __init__(self, jira_client):
        """
        Initializes the data service with a connected JiraClient instance.
        """
        self.client = jira_client.client
        self.is_connected = jira_client.is_connected

        if not self.is_connected():
            logger.error("JiraDataService cannot initialize: Client is not connected.")
            raise ConnectionError("JiraDataService cannot initialize: Client is not connected.")

    def get_user_story_details(self, issue_key, ac_field_id):
        """
        Fetches the Summary, Description, and Acceptance Criteria
        for a given Jira issue key using the connected client.
        """

        try:
            issue = self.client.issue(issue_key)

            summary = issue.fields.summary
            description = issue.fields.description

            # Use the dynamically discovered/passed AC field ID
            acceptance_criteria = getattr(issue.fields, ac_field_id, "AC field not found/empty.")

            logger.info(f"Successfully retrieved issue details for {issue_key}. AC Field ID used: {ac_field_id}")

            return {
                "summary": summary,
                "description": description,
                "acceptance_criteria": acceptance_criteria
            }

        except Exception as e:
            logger.error(f"Error fetching issue {issue_key}: {e}")
            return None