import logging
import os
import json
from datetime import datetime
import sys

LOG_FOLDER = "logs"
os.makedirs(LOG_FOLDER, exist_ok=True)

# One log file per run — starts with "Jira_"
SESSION_ID = datetime.now().strftime("%Y%m%d_%H%M%S")
LOG_FILE_PATH = os.path.join(LOG_FOLDER, f"Jira_{SESSION_ID}.jsonl")

# ---------- JSON Formatter (clean, no file/line) ----------
class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "logger": record.name,
            "level": record.levelname,
            "message": record.getMessage()
        }
        return json.dumps(log_record)


# ---------- Color Console Formatter ----------
COLORS = {
    "DEBUG": "\033[37m",
    "INFO": "\033[36m",
    "WARNING": "\033[33m",
    "ERROR": "\033[31m",
    "CRITICAL": "\033[41m\033[97m",
    "RESET": "\033[0m",
}

class ColorFormatter(logging.Formatter):
    def format(self, record):
        color = COLORS.get(record.levelname, COLORS["RESET"])
        message = super().format(record)
        return f"{color}{message}{COLORS['RESET']}"


def setup_logger(name, level=logging.INFO):
    logger = logging.getLogger(name)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # -------- Console Handler (colored) --------
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(
        ColorFormatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    )
    logger.addHandler(console_handler)

    # -------- JSON File Handler (clean JSON) --------
    file_handler = logging.FileHandler(LOG_FILE_PATH, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(JsonFormatter())
    logger.addHandler(file_handler)

    # -------- Real-time flushing --------
    class FlushHandler(logging.Handler):
        def emit(self, record):
            for handler in logger.handlers:
                try:
                    handler.flush()
                except:
                    pass

    logger.addHandler(FlushHandler(logging.DEBUG))

    logger.propagate = False
    return logger
