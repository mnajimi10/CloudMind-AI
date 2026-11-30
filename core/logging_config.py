import logging
import sys

from core.config import get_settings


def setup_logging():
    settings = get_settings()

    log_level = (
        logging.WARNING
        if settings.ENVIRONMENT == "testing"
        else logging.INFO
    )

    logging.basicConfig(
        level=log_level,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )