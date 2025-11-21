# Script/config_handler.py

import configparser
import os


class Configuration:
    """
    Handles reading and storing configuration settings from config.ini.
    """

    def __init__(self, filename='config/config.ini', section='jira'):
        """
        Initializes the configuration object by reading the specified file and section.
        """
        self.filename = filename
        self.section = section
        self.config_data = {}
        self._load_config()

    def _load_config(self):
        """Internal method to read the configuration file."""

        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"Configuration file not found: {self.filename}")

        parser = configparser.ConfigParser()
        parser.read(self.filename)

        if parser.has_section(self.section):
            self.config_data = dict(parser.items(self.section))
        else:
            raise configparser.NoSectionError(
                f"Section '{self.section}' not found in the {self.filename} file."
            )

    def get(self, key):
        """Public method to retrieve a specific configuration value."""
        return self.config_data.get(key)

    @property
    def jira_credentials(self):
        """Returns the dictionary of all Jira credentials."""
        return self.config_data