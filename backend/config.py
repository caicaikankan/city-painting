import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./city_paint.db")

CRON_HOUR = int(os.getenv("CRON_HOUR", 8))
CRON_MINUTE = int(os.getenv("CRON_MINUTE", 0))

SEEDREAM_API_KEY = os.getenv("SEEDREAM_API_KEY", "de3e5171-0164-4d9f-84f0-679d69b2f8b5")
SEEDREAM_ENDPOINT = os.getenv("SEEDREAM_ENDPOINT", "ep-20260423153937-g9tdj")
SEEDREAM_MODEL = os.getenv("SEEDREAM_MODEL", "ep-20260423153937-g9tdj")
SEEDREAM_SIZE = os.getenv("SEEDREAM_SIZE", "1440x2560")
SEEDREAM_ENDPOINT_URL = "https://ark.cn-beijing.volces.com/api/v3"

API_PREFIX = os.getenv("API_PREFIX", "/api")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")