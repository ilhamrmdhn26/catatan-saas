"""Konfigurasi dibaca dari environment variables (bukan hardcode di kode)."""
import os
from dotenv import load_dotenv

load_dotenv()  # hanya memuat .env jika ada (mode development)


class Config:
    APP_ENV = os.environ.get("APP_ENV", "development")
    APP_PORT = int(os.environ.get("APP_PORT", 5000))
    APP_NAME = os.environ.get("APP_NAME", "Catatan SaaS")
    DATABASE_URL = os.environ.get("DATABASE_URL", "catatan.db")
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only")
    DEBUG = APP_ENV == "development"
