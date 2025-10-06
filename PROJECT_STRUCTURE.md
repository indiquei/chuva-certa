# ChuvaCerta - Project Structure

```
chuva_certa/
│
├── 📁 api/                          # FastAPI Backend Application
│   ├── __init__.py
│   └── main.py                      # Main API with endpoints
│
├── 📁 frontend/                     # Web Application
│   ├── index.html                   # Main HTML page
│   ├── styles.css                   # CSS styling
│   ├── app.js                       # MapLibre GL JS app
│   ├── 📁 components/               # Reusable UI components
│   └── 📁 widget/                   # Embeddable widget
│
├── 📁 src/                          # Core Python Package
│   ├── __init__.py
│   ├── config.py                    # Configuration management
│   │
│   ├── 📁 data/                     # Data Acquisition & Processing
│   │   ├── __init__.py
│   │   ├── gpm_fetcher.py          # GPM IMERG data fetcher
│   │   ├── merra2_fetcher.py       # MERRA-2 climatology (TODO)
│   │   └── processor.py            # Data preprocessing (TODO)
│   │
│   ├── 📁 model/                    # ML Models & Inference
│   │   ├── __init__.py
│   │   ├── features.py             # Feature engineering (TODO)
│   │   ├── train.py                # Model training (TODO)
│   │   └── inference.py            # Real-time inference (TODO)
│   │
│   └── 📁 utils/                    # Utilities
│       ├── __init__.py
│       ├── logger.py               # Logging configuration
│       └── geo_utils.py            # Geospatial utilities
│
├── 📁 data/                         # Data Storage (gitignored)
│   ├── 📁 raw/                      # Raw NASA data (HDF5, NetCDF)
│   ├── 📁 processed/                # Processed datasets
│   ├── 📁 cache/                    # Temporary cache
│   └── 📁 tiles/                    # Cloud-Optimized GeoTIFF tiles
│
├── 📁 models/                       # Trained Model Artifacts (gitignored)
│   └── nowcast_model.pkl           # Serialized model (TODO)
│
├── 📁 tests/                        # Test Suite
│   ├── test_gpm_fetcher.py         # GPM fetcher tests (TODO)
│   ├── test_api.py                 # API endpoint tests (TODO)
│   └── test_model.py               # Model tests (TODO)
│
├── 📁 notebooks/                    # Jupyter Notebooks
│   └── exploration.ipynb           # Data exploration (TODO)
│
├── 📁 logs/                         # Application Logs
│   └── chuva_certa.log
│
├── 📁 .claude/                      # AI-Assisted Documentation
│   └── 📁 projects/
│       └── 📁 chuva-certa/
│           └── project-overview.md
│
├── .env.example                     # Environment config template
├── .gitignore                       # Git ignore rules
├── docker-compose.yml               # Docker services
├── requirements.txt                 # Python dependencies
├── LICENSE                          # MIT License
├── README.md                        # Project documentation
├── CONTRIBUTING.md                  # Contribution guidelines
├── TODO.md                          # Development roadmap
└── PROJECT_STRUCTURE.md             # This file
```

## 📦 Key Files

### Configuration
- **`.env.example`**: Environment variables template (credentials, AOI, thresholds)
- **`src/config.py`**: Centralized configuration management

### Backend (API)
- **`api/main.py`**: FastAPI application with endpoints:
  - `/health` - System health check
  - `/api/v1/nowcast/current` - Current nowcast GeoJSON
  - `/api/v1/nowcast/timeline` - Forecast timeline
  - `/api/v1/nowcast/location` - Location-specific query
  - `/api/v1/impact/map` - Impact level map
  - `/api/v1/config` - Public configuration

### Frontend
- **`frontend/index.html`**: Main web page with map container
- **`frontend/styles.css`**: Responsive CSS with custom variables
- **`frontend/app.js`**: MapLibre GL map initialization and API integration

### Data Pipeline
- **`src/data/gpm_fetcher.py`**: GPM IMERG data download from GES DISC
- **`src/data/merra2_fetcher.py`**: MERRA-2 climatology (TODO)
- **`src/data/processor.py`**: Data preprocessing and COG generation (TODO)

### Model
- **`src/model/features.py`**: Feature engineering (trend, advection) (TODO)
- **`src/model/train.py`**: Model training script (TODO)
- **`src/model/inference.py`**: Real-time nowcast inference (TODO)

### Utilities
- **`src/utils/logger.py`**: Logging setup with file and console handlers
- **`src/utils/geo_utils.py`**: Geospatial utilities (bbox, distance, grid)

### Infrastructure
- **`docker-compose.yml`**: Services:
  - `api`: FastAPI backend
  - `redis`: Cache for tiles
  - `frontend`: nginx static server
  - `worker`: Scheduled data pipeline

## 📊 Data Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     NASA Data Sources                       │
├─────────────────────────────────────────────────────────────┤
│  GPM IMERG V07 (GES DISC)     MERRA-2 (GES DISC)           │
└──────────────┬─────────────────────────┬────────────────────┘
               │                         │
               ▼                         ▼
    ┌──────────────────┐      ┌──────────────────┐
    │  gpm_fetcher.py  │      │ merra2_fetcher.py│
    │  (Download HDF5) │      │  (Climatology)   │
    └────────┬─────────┘      └─────────┬────────┘
             │                          │
             ▼                          ▼
    ┌────────────────────────────────────────────┐
    │         processor.py                       │
    │  • Spatial cropping (AOI)                  │
    │  • Bias correction (MERRA-2)               │
    │  • Feature extraction                      │
    └─────────────────┬──────────────────────────┘
                      │
                      ▼
    ┌────────────────────────────────────────────┐
    │         inference.py                       │
    │  • Load trained model                      │
    │  • Calculate PoP (0-6h)                    │
    │  • Classify impact levels                  │
    └─────────────────┬──────────────────────────┘
                      │
                      ▼
    ┌────────────────────────────────────────────┐
    │         Output Formats                     │
    │  • Cloud-Optimized GeoTIFF (COG)          │
    │  • GeoJSON (features)                      │
    │  • Tile server (TiTiler)                   │
    └─────────────────┬──────────────────────────┘
                      │
                      ▼
    ┌────────────────────────────────────────────┐
    │         FastAPI Endpoints                  │
    │  • /nowcast/current                        │
    │  • /nowcast/location                       │
    │  • /tiles/{z}/{x}/{y}.png                  │
    └─────────────────┬──────────────────────────┘
                      │
                      ▼
    ┌────────────────────────────────────────────┐
    │         Web Application                    │
    │  • MapLibre GL map                         │
    │  • Timeline slider                         │
    │  • Location tooltips                       │
    └────────────────────────────────────────────┘
```

## 🔧 Development Status

| Component | Status | Files |
|-----------|--------|-------|
| **Project Setup** | ✅ Complete | All config files |
| **API Skeleton** | ✅ Complete | `api/main.py` |
| **Frontend UI** | ✅ Complete | `frontend/*` |
| **Configuration** | ✅ Complete | `src/config.py`, `.env.example` |
| **Utilities** | ✅ Complete | `src/utils/*` |
| **Data Fetchers** | 🚧 In Progress | `src/data/gpm_fetcher.py` (skeleton) |
| **Data Processing** | ⏳ TODO | `src/data/processor.py` |
| **Model Training** | ⏳ TODO | `src/model/train.py` |
| **Model Inference** | ⏳ TODO | `src/model/inference.py` |
| **Tests** | ⏳ TODO | `tests/*` |
| **Documentation** | 🚧 In Progress | README, TODO, this file |

---

**Last Updated**: 2025-10-05
**Next Priority**: Implement NASA data fetching and authentication
