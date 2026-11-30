from core.config import get_settings


settings = get_settings()

print("Application:", settings.APP_NAME)
print("Version:", settings.APP_VERSION)
print("Environment:", settings.ENVIRONMENT)
print("Database host:", settings.DB_HOST)
print("Database port:", settings.DB_PORT)
print("Database name:", settings.DB_NAME)