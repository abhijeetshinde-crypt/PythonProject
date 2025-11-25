# Utility/gemini_service.py

from google import genai
from google.genai.errors import APIError
from Script.config_handler import Configuration
from Utility.logging_config import setup_logger

logger = setup_logger(__name__)


class GeminiService:
    """
    Service Object for interacting with the Google Gemini API to generate test cases.
    """

    def __init__(self):
        """Initializes the Gemini client using the API key from config.ini."""
        self.client = None
        self._load_config_and_connect()

    def _load_config_and_connect(self):
        """Loads API key and initializes the Gemini client."""
        try:
            gemini_config = Configuration(section='gemini')
            api_key = gemini_config.get('api_key')

            if not api_key or api_key == 'YOUR_GEMINI_API_KEY_HERE':
                logger.error("Gemini API Key missing or not updated in config.ini.")
                return

            self.client = genai.Client(api_key=api_key)
            logger.info("Gemini Service initialized successfully.")

        except Exception as e:
            logger.error(f"Gemini Service Initialization Error: {e}")
            self.client = None

    def generate_test_cases(self, summary, description, acceptance_criteria, issue_key):
        """
        Sends the user story details to Gemini to generate test cases in a tabular format.
        """
        if not self.client:
            logger.error("Gemini service is not available. Cannot generate test cases.")
            return "Gemini service is not available. Check API key."

        logger.info(f"Generating test cases for {issue_key} using Gemini...")

        # --- UPDATED PROMPT FOR TABULAR EXCEL FORMAT ---
        prompt = f"""
        Act as a highly detailed and experienced QA Engineer.
        Generate comprehensive test cases in a **Markdown table format** for the following User Story from Jira. 
        Focus on functional tests, negative tests, and edge cases. Separate functional tests, negative tests, and edge cases. Don't create duplicate test steps.

        **The table MUST include the following columns in order:**
        1. Action (The step the user takes)
        2. Data (Input data or test environment details)
        3. Expected Result (What the system should do)
        4. Actual Result (Leave this column completely blank, as it will be filled after testing)

        User Story (Key: {issue_key}):
        ---
        SUMMARY: {summary}

        DESCRIPTION: {description}

        ---

        Provide only the Markdown table in your response, starting with the header row.
        """
        # --- END UPDATED PROMPT ---

        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            logger.info("Successfully received response from Gemini.")
            return response.text

        except APIError as e:
            logger.error(f"Gemini API Error: Failed to generate content. {e}")
            return f"Gemini API Error: Failed to generate content. {e}"
        except Exception as e:
            logger.error(f"An unexpected error occurred during generation: {e}")
            return f"An unexpected error occurred during generation: {e}"