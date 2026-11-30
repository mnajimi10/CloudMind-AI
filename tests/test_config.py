import pytest
from pydantic import ValidationError

from core.config import Settings


def test_development_configuration():
    settings = Settings(
        ENVIRONMENT="development",
        DEBUG=True,
    )

    assert settings.ENVIRONMENT == "development"
    assert settings.DEBUG is True


def test_testing_configuration():
    settings = Settings(
        ENVIRONMENT="testing",
        DEBUG=False,
    )

    assert settings.ENVIRONMENT == "testing"
    assert settings.DEBUG is False


def test_production_rejects_debug():
    with pytest.raises(ValidationError):
        Settings(
            ENVIRONMENT="production",
            DEBUG=True,
            DB_PASSWORD="secure-password",
        )


def test_production_requires_key_vault():
    with pytest.raises(ValidationError):
        Settings(
            ENVIRONMENT="production",
            DEBUG=False,
            DB_SSL_MODE="verify-full",
            KEY_VAULT_URL=None,
        )


def test_production_requires_secure_ssl():
    with pytest.raises(ValidationError):
        Settings(
            ENVIRONMENT="production",
            DEBUG=False,
            KEY_VAULT_URL="https://example.vault.azure.net/",
            DB_SSL_MODE="disable",
        )


def test_invalid_environment_is_rejected():
    with pytest.raises(ValidationError):
        Settings(ENVIRONMENT="staging")