import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROPEL_AUTH_URL = os.getenv("propel_auth_url")
    PROPEL_AUTH_KEY = os.getenv("propel_auth_api_key")

    if not PROPEL_AUTH_URL or not PROPEL_AUTH_KEY:
        raise ValueError("Missing PropelAuth environment variables")

settings = Settings()
