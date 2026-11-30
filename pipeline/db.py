
import ssl

import pg8000

from core.config import get_settings
from core.secrets import get_database_password


def get_connection():
    settings = get_settings()

    ssl_context = None

    if settings.DB_SSL_MODE == "verify-full":
        ssl_context = ssl.create_default_context(
            cafile=settings.DB_SSL_CA_FILE
        )

    return pg8000.connect(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database=settings.DB_NAME,
        user=settings.DB_USER,
        password=get_database_password(),
        ssl_context=ssl_context,
    )
