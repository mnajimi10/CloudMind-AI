
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

from core.config import get_settings


def get_database_password() -> str:
    settings = get_settings()

    if not settings.KEY_VAULT_URL:
        if not settings.DB_PASSWORD:
            raise ValueError("Database password is not configured.")
        return settings.DB_PASSWORD

    credential = DefaultAzureCredential()

    try:
        client = SecretClient(
            vault_url=settings.KEY_VAULT_URL,
            credential=credential,
        )

        secret = client.get_secret(
            settings.DB_PASSWORD_SECRET_NAME
        )

        if not secret.value:
            raise ValueError("Database password secret is empty.")

        return secret.value

    finally:
        credential.close()
