import logging
from .config import CONFIG

def get_logger(name: str):
    log_level = CONFIG["log_level"]
    logging.basicConfig(
        level=getattr(logging, log_level),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    return logging.getLogger(name)
