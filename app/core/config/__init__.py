# backend/app/core/config/__init__.py
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env values (if file exists) before importing settings classes
project_root = Path(__file__).resolve().parent.parent.parent
dotenv_path = project_root / ".env"
if dotenv_path.exists():
    load_dotenv(dotenv_path)
else:
    load_dotenv()

from .settings.development_settings import DevelopmentSettings
from .settings.staging_settings import StagingSettings
from .settings.production_settings import ProductionSettings

# Determine the environment (default to development if not set)
environment = os.getenv("FASTAPI_ENV", "development")
if environment not in ("development", "staging", "production"):
    environment = "development"

# Import the appropriate settings based on the environment
if environment == "development":
    ProjectSettings = DevelopmentSettings
elif environment == "staging":
    ProjectSettings = StagingSettings
elif environment == "production":
    ProjectSettings = ProductionSettings
else:
    raise ValueError(f"Invalid environment: {environment}")

# Create an instance of the selected settings class
settings = ProjectSettings()
