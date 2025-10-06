"""
ChuvaCerta API - Main FastAPI application

Provides REST endpoints for nowcast data access and tile serving.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import List, Optional
import logging
from datetime import datetime

# Import configuration
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from src import config

# Setup logging
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="ChuvaCerta API",
    description="Hyperlocal rain nowcasting for São José do Rio Preto",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ========================================
# Health Check Endpoints
# ========================================

@app.get("/health", tags=["System"])
async def health_check():
    """
    System health check endpoint.

    Returns API status, configuration, and system information.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "0.1.0",
        "config": {
            "aoi": config.AOI_BBOX,
            "forecast_lead_times": config.FORECAST_LEAD_TIMES,
            "model_resolution": config.MODEL_RESOLUTION,
            "debug": config.DEBUG
        }
    }


@app.get("/", tags=["System"])
async def root():
    """
    API root endpoint with quick start information.
    """
    return {
        "message": "ChuvaCerta API - Hyperlocal Rain Nowcasting",
        "challenge": "NASA Space Apps 2024 - Will It Rain On My Parade?",
        "docs": "/docs",
        "endpoints": {
            "current_nowcast": "/api/v1/nowcast/current",
            "timeline": "/api/v1/nowcast/timeline",
            "location_query": "/api/v1/nowcast/location",
            "impact_map": "/api/v1/impact/map",
            "health": "/health"
        },
        "region": "São José do Rio Preto, Brazil",
        "aoi": config.AOI_BBOX
    }


# ========================================
# Nowcast Endpoints
# ========================================

@app.get("/api/v1/nowcast/current", tags=["Nowcast"])
async def get_current_nowcast():
    """
    Get current nowcast (0-hour forecast).

    Returns GeoJSON FeatureCollection with PoP values for each grid cell.

    **Response Schema:**
    - type: FeatureCollection
    - features: Array of grid cells with PoP values
    - metadata: Forecast timestamp, lead_time, etc.
    """
    # TODO: Implement actual nowcast data retrieval
    # For now, return mock structure

    logger.info("Fetching current nowcast data")

    return {
        "type": "FeatureCollection",
        "metadata": {
            "timestamp": datetime.utcnow().isoformat(),
            "lead_time_hours": 0,
            "resolution_degrees": config.MODEL_RESOLUTION,
            "aoi": config.AOI_BBOX,
            "status": "mock_data"
        },
        "features": [
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [config.MAP_CENTER_LON, config.MAP_CENTER_LAT]
                },
                "properties": {
                    "pop": 0.35,  # Probability of Precipitation (0-1)
                    "impact_level": "light",
                    "expected_intensity_mm_hr": 1.2
                }
            }
        ]
    }


@app.get("/api/v1/nowcast/timeline", tags=["Nowcast"])
async def get_forecast_timeline():
    """
    Get forecast timeline for all configured lead times.

    Returns array of nowcasts for 0h, 2h, 4h, 6h (configurable).
    """
    logger.info("Fetching forecast timeline")

    forecasts = []
    for lead_time in config.FORECAST_LEAD_TIMES:
        forecasts.append({
            "lead_time_hours": lead_time,
            "timestamp": datetime.utcnow().isoformat(),
            "url": f"/api/v1/nowcast/current?lead_time={lead_time}"
        })

    return {
        "forecasts": forecasts,
        "metadata": {
            "generated_at": datetime.utcnow().isoformat(),
            "aoi": config.AOI_BBOX
        }
    }


@app.get("/api/v1/nowcast/location", tags=["Nowcast"])
async def get_location_nowcast(
    lat: float = Query(..., ge=-90, le=90, description="Latitude"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude"),
    lead_time: int = Query(0, ge=0, le=6, description="Forecast lead time in hours")
):
    """
    Get PoP forecast for a specific location.

    **Parameters:**
    - lat: Latitude (-90 to 90)
    - lon: Longitude (-180 to 180)
    - lead_time: Forecast lead time in hours (0-6)

    **Returns:**
    - PoP value (0-1)
    - Impact level (light/moderate/heavy/none)
    - Expected intensity (mm/hr)
    """
    # Validate location is within AOI
    if not (config.AOI_MIN_LON <= lon <= config.AOI_MAX_LON and
            config.AOI_MIN_LAT <= lat <= config.AOI_MAX_LAT):
        raise HTTPException(
            status_code=400,
            detail=f"Location ({lat}, {lon}) is outside the Area of Interest. "
                   f"AOI bounds: {config.AOI_BBOX}"
        )

    logger.info(f"Querying nowcast for location: ({lat}, {lon}), lead_time: {lead_time}h")

    # TODO: Implement actual spatial query to nowcast grid
    # For now, return mock data

    return {
        "location": {
            "lat": lat,
            "lon": lon
        },
        "forecast": {
            "lead_time_hours": lead_time,
            "timestamp": datetime.utcnow().isoformat(),
            "pop": 0.42,
            "impact_level": "moderate",
            "expected_intensity_mm_hr": 3.5
        }
    }


# ========================================
# Impact Map Endpoints
# ========================================

@app.get("/api/v1/impact/map", tags=["Impact"])
async def get_impact_map(
    lead_time: int = Query(0, ge=0, le=6, description="Forecast lead time in hours")
):
    """
    Get categorical impact map (light/moderate/heavy rain zones).

    Returns GeoJSON with impact level polygons.
    """
    logger.info(f"Fetching impact map for lead_time: {lead_time}h")

    return {
        "type": "FeatureCollection",
        "metadata": {
            "timestamp": datetime.utcnow().isoformat(),
            "lead_time_hours": lead_time,
            "thresholds": {
                "light_mm_hr": config.THRESHOLD_LIGHT,
                "moderate_mm_hr": config.THRESHOLD_MODERATE,
                "heavy_mm_hr": config.THRESHOLD_HEAVY
            }
        },
        "features": []  # TODO: Implement impact zone polygons
    }


# ========================================
# Configuration Endpoints
# ========================================

@app.get("/api/v1/config", tags=["Configuration"])
async def get_config():
    """
    Get public API configuration.

    Returns AOI bounds, thresholds, and other public settings.
    """
    return {
        "aoi": {
            "bounds": config.AOI_BBOX,
            "center": [config.MAP_CENTER_LON, config.MAP_CENTER_LAT],
            "initial_zoom": config.MAP_INITIAL_ZOOM
        },
        "forecast": {
            "lead_times_hours": config.FORECAST_LEAD_TIMES,
            "resolution_degrees": config.MODEL_RESOLUTION,
            "update_interval_minutes": config.DATA_UPDATE_INTERVAL
        },
        "impact_thresholds_mm_hr": {
            "light": config.THRESHOLD_LIGHT,
            "moderate": config.THRESHOLD_MODERATE,
            "heavy": config.THRESHOLD_HEAVY
        }
    }


# ========================================
# Error Handlers
# ========================================

@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Custom 404 handler"""
    return JSONResponse(
        status_code=404,
        content={
            "error": "Endpoint not found",
            "message": "Please check the API documentation at /docs",
            "path": str(request.url)
        }
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Custom 500 handler"""
    logger.error(f"Internal server error: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": "An unexpected error occurred. Please try again later."
        }
    )


# ========================================
# Startup/Shutdown Events
# ========================================

@app.on_event("startup")
async def startup_event():
    """Run on API startup"""
    logger.info("=" * 50)
    logger.info("ChuvaCerta API Starting...")
    logger.info(f"Environment: {'Development' if config.DEBUG else 'Production'}")
    logger.info(f"AOI: {config.AOI_BBOX}")
    logger.info(f"Model Resolution: {config.MODEL_RESOLUTION}°")
    logger.info(f"Forecast Lead Times: {config.FORECAST_LEAD_TIMES} hours")
    logger.info("=" * 50)

    # Validate configuration
    if not config.validate_config():
        logger.warning("⚠️  Configuration validation failed - check settings in .env")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on API shutdown"""
    logger.info("ChuvaCerta API shutting down...")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=config.API_HOST,
        port=config.API_PORT,
        reload=config.API_RELOAD,
        log_level=config.LOG_LEVEL.lower()
    )
