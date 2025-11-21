# Utility/logging_config.py

import logging
import sys
import os
from datetime import datetime


def setup_logger(name, log_level=logging.INFO):
    """
    Sets up and configures a logger instance with both console and file handlers,
    saving the log file inside the 'logs' directory with a dynamic name.
    """
    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # --- Dynamic File Name Generation ---
    now = datetime.now()
    h_last = now.hour % 10
    m_last = now.minute % 10
    s_last = now.second % 10

    LOG_FILE_NAME = f"logs_{h_last}_{m_last}_{s_last}.log"

    LOG_FOLDER = 'logs'
    LOG_FILE = os.path.join(LOG_FOLDER, LOG_FILE_NAME)
    # --- End Dynamic File Name Generation ---

    # Prevents log messages from being sent multiple times
    if not logger.handlers:

        # --- 1. Folder Management ---
        if not os.path.exists(LOG_FOLDER):
            try:
                os.makedirs(LOG_FOLDER)
                print(f"Created log directory: {LOG_FOLDER}")
            except OSError as e:
                print(f"Error creating log directory '{LOG_FOLDER}': {e}", file=sys.stderr)
                pass

        # Define the formatter (used for both console and file)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # --- 2. Console Handler ---
        ch = logging.StreamHandler(sys.stdout)
        ch.setLevel(logging.DEBUG)
        ch.setFormatter(formatter)
        logger.addHandler(ch)

        # --- 3. File Handler ---
        if os.path.exists(LOG_FOLDER):
            try:
                # Use 'w' mode to create a new file for this unique log session
                fh = logging.FileHandler(LOG_FILE, mode='w')
                fh.setLevel(logging.INFO)
                fh.setFormatter(formatter)
                logger.addHandler(fh)

            except Exception as e:
                print(f"Error setting up FileHandler for '{LOG_FILE}': {e}", file=sys.stderr)

    return logger