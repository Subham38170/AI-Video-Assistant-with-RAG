import logging
import os
from datetime import datetime
import time

LOG_DIR = 'logs'
os.makedirs(LOG_DIR,exist_ok=True)

#Custom color formatter for console
class CustomFormatter(logging.Formatter):
    #ANSI codes for colors
    grey = "\x1b[38;20m"
    yellow = "\x1b[33;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"

    fmt = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"

    FORMATS = {
        logging.DEBUG: grey + fmt + reset,
        logging.INFO: grey + fmt + reset,
        logging.WARNING: yellow + fmt + reset,
        logging.ERROR: red + fmt + reset,
        logging.CRITICAL: bold_red + fmt + reset,
    }

    def format(self, record):
        formatter = logging.Formatter(
            self.FORMATS.get(record.levelno),
            "%Y-%m-%d %H:%M:%S"
        )
        return formatter.format(record)



def get_logger(name: str = 'main_app') -> logging.Logger:
    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger
    
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%p")
    log_file = os.path.join(LOG_DIR, f"app_{timestamp}.log")

    #File Handler All logs
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)


    #Error handler
    error_file = os.path.join(LOG_DIR, f"error_{timestamp}.log")

    error_handler = logging.FileHandler(error_file)
    error_handler.setLevel(logging.ERROR)


    #Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )
   

    file_handler.setFormatter(formatter)
    error_handler.setFormatter(formatter)
    console_handler.setFormatter(CustomFormatter())

    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)

    return logger





