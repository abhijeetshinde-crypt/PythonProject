# Script/jira_client.py

from jira import JIRA, JIRAError

from Script.config_handler import Configuration
from Utility.logging_config import setup_logger

logger = setup_logger(__name__)


class JiraClient:
    """
    A Service Object class to manage the connection, authentication,
    and general metadata operations (like field discovery).
    """

    def __init__(self):
        self.client = None
        self._load_config_and_connect()

    def _load_config_and_connect(self):
        """Internal method to handle configuration loading and connection."""

        try:
            app_config = Configuration()
            credentials = app_config.jira_credentials

            JIRA_SERVER = credentials.get('server')
            logger.info(f"Successfully fetch server {JIRA_SERVER}.")
            JIRA_USER = credentials.get('user')
            logger.info(f"Successfully fetch user {JIRA_USER}.")
            JIRA_API_TOKEN = credentials.get('token')
            logger.info(f"Successfully fetch API {JIRA_API_TOKEN}.")
            logger.info("Configuration data loaded successfully.")

        except Exception as e:
            logger.error(f"Configuration Initialization Error: {e}")
            return

        try:
            self.client = JIRA(
                server=JIRA_SERVER,
                basic_auth=(JIRA_USER, JIRA_API_TOKEN)
            )
            logger.info("Successfully connected to Jira.")

        except Exception as e:
            logger.error(f"General Connection Error: Details: {e}")
            self.client = None

    def is_connected(self):
        """Returns True if the Jira client object is active."""
        return self.client is not None

    def get_my_info(self):
        """Fetches the current user's profile information."""
        if not self.is_connected():
            logger.warning("Attempted to get user info without active connection.")
            return None
        try:
            myself = self.client.myself()
            return myself
        except Exception as e:
            logger.error(f"Error fetching user info: {e}")
            return None

    def discover_custom_field_id(self, issue_key, field_name_keyword):
        """
        Automates the discovery of a Custom Field ID by searching the field names
        in the issue metadata for a given keyword.
        """
        if not self.is_connected():
            logger.warning("Attempted field discovery without active Jira connection.")
            return None

        try:
            issue = self.client.issue(issue_key, fields='*')
            raw_fields = issue.raw['fields']

            for field_key, field_value in raw_fields.items():

                field_name = None
                if field_key.startswith('customfield_') and isinstance(field_value, dict) and 'name' in field_value:
                    field_name = field_value['name']

                if field_name and field_name_keyword.lower() in field_name.lower():
                    logger.info(f"Discovered Custom Field ID: {field_key} ('{field_name}')")
                    return field_key

            logger.warning(
                f"Could not find a field containing the keyword '{field_name_keyword}' on issue {issue_key}.")
            return None

        except Exception as e:
            logger.error(f"Error during field discovery for {issue_key}: {e}")
            return None