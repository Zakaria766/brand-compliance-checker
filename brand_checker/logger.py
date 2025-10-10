import logging
from logging.handlers import RotatingFileHandler
import os

try:
    import colorlog
except ImportError:
    colorlog = None  # graceful fallback if colorlog isn't installed


LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "app.log")
os.makedirs(LOG_DIR, exist_ok=True)

# ---------------------------------------------------------------------
# Create main logger
# ---------------------------------------------------------------------
logger = logging.getLogger("brand_guideline_checker")
logger.setLevel(logging.DEBUG)  # capture everything; handlers filter levels

# ---------------------------------------------------------------------
# File handler (rotating)
# ---------------------------------------------------------------------
file_handler = RotatingFileHandler(
    LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
)
file_handler.setLevel(logging.DEBUG)
file_formatter = logging.Formatter(
    "[%(asctime)s] [%(levelname)-8s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)

# ---------------------------------------------------------------------
# Console handler (with colors if available)
# ---------------------------------------------------------------------
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

if colorlog:
    color_formatter = colorlog.ColoredFormatter(
        fmt="%(log_color)s[%(asctime)s] [%(levelname)-8s]%(reset)s %(white)s%(message)s",
        datefmt="%H:%M:%S",
        log_colors={
            "DEBUG": "cyan",
            "INFO": "green",
            "WARNING": "yellow",
            "ERROR": "red",
            "CRITICAL": "bold_red",
        },
    )
    console_handler.setFormatter(color_formatter)
else:
    # fallback to simple non-colored formatter
    console_formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)-8s] %(message)s", datefmt="%H:%M:%S"
    )
    console_handler.setFormatter(console_formatter)

logger.addHandler(console_handler)

# ---------------------------------------------------------------------
# Usage example
# ---------------------------------------------------------------------
if __name__ == "__main__":
    logger.debug("Debug message (useful for developers).")
    logger.info("Informational message (normal operation).")
    logger.warning("Warning message (something looks off).")
    logger.error("Error message (operation failed).")
    logger.critical("Critical message (serious failure).")
