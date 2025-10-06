"""
Configuration management for ChuvaCerta.

Loads environment variables and provides centralized access to configuration.
"""

import os
from pathlib import Path
from typing import Tuple

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ========================================
# Project Paths
# ========================================
PROJECT_ROOT = Path(__file__).parent.parent
DATA_ROOT = PROJECT_ROOT / "data"
DATA_RAW_DIR = Path(os.getenv("DATA_RAW_DIR", DATA_ROOT / "raw"))
DATA_PROCESSED_DIR = Path(os.getenv("DATA_PROCESSED_DIR", DATA_ROOT / "processed"))
DATA_CACHE_DIR = Path(os.getenv("DATA_CACHE_DIR", DATA_ROOT / "cache"))
MODEL_ARTIFACTS_DIR = Path(os.getenv("MODEL_ARTIFACTS_DIR", PROJECT_ROOT / "models"))

# Ensure directories exist
for directory in [DATA_RAW_DIR, DATA_PROCESSED_DIR, DATA_CACHE_DIR, MODEL_ARTIFACTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# ========================================
# NASA Earthdata Authentication
# ========================================
NASA_EARTHDATA_USERNAME = os.getenv("NASA_EARTHDATA_USERNAME", "")
NASA_EARTHDATA_PASSWORD = os.getenv("NASA_EARTHDATA_PASSWORD", "")

if not NASA_EARTHDATA_USERNAME or not NASA_EARTHDATA_PASSWORD:
    import warnings
    warnings.warn(
        "NASA Earthdata credentials not found in environment. "
        "Please set NASA_EARTHDATA_USERNAME and NASA_EARTHDATA_PASSWORD in .env file."
    )

# ========================================
# Area of Interest (AOI) - São José do Rio Preto
# ========================================
AOI_MIN_LON = float(os.getenv("AOI_MIN_LON", "-49.7"))
AOI_MIN_LAT = float(os.getenv("AOI_MIN_LAT", "-21.3"))
AOI_MAX_LON = float(os.getenv("AOI_MAX_LON", "-49.1"))
AOI_MAX_LAT = float(os.getenv("AOI_MAX_LAT", "-20.8"))

# Bounding box as tuple (min_lon, min_lat, max_lon, max_lat)
AOI_BBOX: Tuple[float, float, float, float] = (
    AOI_MIN_LON,
    AOI_MIN_LAT,
    AOI_MAX_LON,
    AOI_MAX_LAT
)

# Center coordinates for map display
MAP_CENTER_LAT = float(os.getenv("MAP_CENTER_LAT", "-21.05"))
MAP_CENTER_LON = float(os.getenv("MAP_CENTER_LON", "-49.4"))
MAP_INITIAL_ZOOM = int(os.getenv("MAP_INITIAL_ZOOM", "10"))

# ========================================
# Data Source Configuration
# ========================================

# GPM IMERG settings
IMERG_PRODUCT = os.getenv("IMERG_PRODUCT", "3IMERGHHE")  # Early Run
IMERG_VERSION = os.getenv("IMERG_VERSION", "07")
IMERG_BASE_URL = "https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3"

# MERRA-2 settings
MERRA2_COLLECTION = os.getenv("MERRA2_COLLECTION", "M2TMNXFLX")
MERRA2_VERSION = os.getenv("MERRA2_VERSION", "5.12.4")
MERRA2_BASE_URL = "https://goldsmr4.gesdisc.eosdis.nasa.gov/data/MERRA2"

# Update frequency (minutes)
DATA_UPDATE_INTERVAL = int(os.getenv("DATA_UPDATE_INTERVAL", "30"))

# ========================================
# Model Configuration
# ========================================

# Spatial resolution (degrees)
MODEL_RESOLUTION = float(os.getenv("MODEL_RESOLUTION", "0.1"))

# Forecast lead times (hours)
FORECAST_LEAD_TIMES_STR = os.getenv("FORECAST_LEAD_TIMES", "0,2,4,6")
FORECAST_LEAD_TIMES = [int(x) for x in FORECAST_LEAD_TIMES_STR.split(",")]

# Impact thresholds (mm/hr)
THRESHOLD_LIGHT = float(os.getenv("THRESHOLD_LIGHT", "0.1"))
THRESHOLD_MODERATE = float(os.getenv("THRESHOLD_MODERATE", "2.5"))
THRESHOLD_HEAVY = float(os.getenv("THRESHOLD_HEAVY", "10.0"))

# Model checkpoint path
MODEL_CHECKPOINT = Path(os.getenv("MODEL_CHECKPOINT", MODEL_ARTIFACTS_DIR / "nowcast_model.pkl"))

# ========================================
# API Configuration
# ========================================
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
API_RELOAD = os.getenv("API_RELOAD", "true").lower() == "true"
API_WORKERS = int(os.getenv("API_WORKERS", "1"))

# CORS allowed origins
CORS_ORIGINS_STR = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")
CORS_ORIGINS = [origin.strip() for origin in CORS_ORIGINS_STR.split(",")]

# Rate limiting
RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", "60"))

# ========================================
# Tile Server Configuration
# ========================================
TILE_CACHE_DIR = Path(os.getenv("TILE_CACHE_DIR", DATA_ROOT / "tiles"))
TILE_CACHE_TTL = int(os.getenv("TILE_CACHE_TTL", "1800"))  # seconds

# Color ramps
COLORMAP_POP = os.getenv("COLORMAP_POP", "viridis")
COLORMAP_IMPACT = os.getenv("COLORMAP_IMPACT", "RdYlBu_r")

# Ensure tile cache directory exists
TILE_CACHE_DIR.mkdir(parents=True, exist_ok=True)

# ========================================
# Logging Configuration
# ========================================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = Path(os.getenv("LOG_FILE", PROJECT_ROOT / "logs" / "chuva_certa.log"))

# Ensure log directory exists
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

# ========================================
# Development & Testing
# ========================================
DEBUG = os.getenv("DEBUG", "true").lower() == "true"
TESTING = os.getenv("TESTING", "false").lower() == "true"

# Sample data mode
USE_SAMPLE_DATA = os.getenv("USE_SAMPLE_DATA", "false").lower() == "true"
SAMPLE_DATA_DATE = os.getenv("SAMPLE_DATA_DATE", "2025-10-01")

# ========================================
# Monitoring (Optional)
# ========================================
SENTRY_DSN = os.getenv("SENTRY_DSN", "")


def validate_config() -> bool:
    """
    Validate configuration settings.

    Returns:
        bool: True if configuration is valid, False otherwise
    """
    errors = []

    # Check NASA credentials
    if not NASA_EARTHDATA_USERNAME or not NASA_EARTHDATA_PASSWORD:
        errors.append("NASA Earthdata credentials not configured")

    # Validate AOI bounds
    if not (AOI_MIN_LON < AOI_MAX_LON):
        errors.append(f"Invalid AOI longitude bounds: {AOI_MIN_LON} >= {AOI_MAX_LON}")

    if not (AOI_MIN_LAT < AOI_MAX_LAT):
        errors.append(f"Invalid AOI latitude bounds: {AOI_MIN_LAT} >= {AOI_MAX_LAT}")

    # Validate thresholds
    if not (THRESHOLD_LIGHT < THRESHOLD_MODERATE < THRESHOLD_HEAVY):
        errors.append("Invalid impact thresholds: must be LIGHT < MODERATE < HEAVY")

    if errors:
        print("⚠️  Configuration validation failed:")
        for error in errors:
            print(f"   - {error}")
        return False

    return True


if __name__ == "__main__":
    print("ChuvaCerta Configuration")
    print("=" * 50)
    print(f"Project Root: {PROJECT_ROOT}")
    print(f"Data Directory: {DATA_ROOT}")
    print(f"AOI: {AOI_BBOX}")
    print(f"Model Resolution: {MODEL_RESOLUTION}°")
    print(f"Forecast Lead Times: {FORECAST_LEAD_TIMES} hours")
    print(f"Impact Thresholds: Light={THRESHOLD_LIGHT}, Moderate={THRESHOLD_MODERATE}, Heavy={THRESHOLD_HEAVY} mm/hr")
    print(f"API: {API_HOST}:{API_PORT}")
    print(f"Debug Mode: {DEBUG}")
    print("=" * 50)

    if validate_config():
        print("✅ Configuration is valid")
    else:
        print("❌ Configuration validation failed")
