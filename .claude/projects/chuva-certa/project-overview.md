# ChuvaCerta - Project Overview

**Created**: 2025-10-05
**Status**: Initial Setup Complete
**Challenge**: NASA Space Apps 2024 - "Will It Rain On My Parade?"

## 📋 Project Summary

ChuvaCerta is a hyperlocal rain nowcasting system for São José do Rio Preto, Brazil. It transforms NASA open data (GPM IMERG V07 and MERRA-2) into actionable 0-6 hour precipitation forecasts at neighborhood scale.

## 🎯 Core Objectives

1. **Data Integration**: Fetch and process NASA satellite precipitation data
2. **Nowcasting Model**: Develop lightweight ML model for short-range PoP
3. **REST API**: Provide programmatic access to forecast data
4. **Web Application**: Interactive map interface for end users
5. **Embeddable Widget**: Shareable component for event websites

## 🏗️ Project Structure

```
chuva_certa/
├── api/                    # FastAPI backend
│   ├── __init__.py
│   └── main.py            # Main API application with endpoints
├── frontend/              # Web application
│   ├── index.html         # Main HTML page
│   ├── styles.css         # CSS styles
│   ├── app.js             # MapLibre GL JS application
│   ├── components/        # Reusable UI components
│   └── widget/            # Embeddable widget version
├── src/                   # Core Python package
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── data/              # Data acquisition
│   │   ├── __init__.py
│   │   └── gpm_fetcher.py # GPM IMERG data fetcher
│   ├── model/             # ML models
│   │   └── __init__.py
│   └── utils/             # Utilities
│       ├── __init__.py
│       ├── logger.py      # Logging configuration
│       └── geo_utils.py   # Geospatial utilities
├── data/                  # Data storage (gitignored)
│   ├── raw/               # Raw NASA data
│   ├── processed/         # Processed datasets
│   ├── cache/             # Temporary cache
│   └── tiles/             # COG tiles
├── models/                # Trained model artifacts
├── tests/                 # Test suite
├── notebooks/             # Jupyter notebooks for exploration
├── logs/                  # Application logs
├── .claude/               # AI-assisted documentation
│   └── projects/
│       └── chuva-certa/
│           └── project-overview.md
├── .env.example           # Environment configuration template
├── .gitignore
├── docker-compose.yml     # Docker services configuration
├── requirements.txt       # Python dependencies
├── LICENSE                # MIT License
├── README.md              # Project documentation
├── CONTRIBUTING.md        # Contribution guidelines
└── TODO.md                # Development roadmap
```

## 🛠️ Technology Stack

### Backend
- **Language**: Python 3.10+
- **Framework**: FastAPI
- **Data Processing**: xarray, rioxarray, numpy, pandas
- **Geospatial**: rasterio, geopandas, pyproj
- **Machine Learning**: scikit-learn, scipy
- **Tile Server**: TiTiler, rio-cogeo

### Frontend
- **Map Library**: MapLibre GL JS
- **Language**: Vanilla JavaScript (ES6+)
- **Styling**: CSS3 with custom variables

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Cache**: Redis
- **Web Server**: nginx (static files)

### Data Sources
- **NASA GPM IMERG V07**: Near-real-time precipitation
- **MERRA-2**: Climatology for bias correction
- **OpenStreetMap**: Base map tiles
- **IBGE**: Municipal boundaries

## 📊 Data Pipeline

```
NASA GES DISC APIs
        ↓
GPM IMERG Fetcher (src/data/gpm_fetcher.py)
        ↓
Spatial Cropping (AOI: São José do Rio Preto)
        ↓
Bias Correction (MERRA-2 climatology)
        ↓
Feature Engineering (trend, advection)
        ↓
Nowcast Model (logistic regression + advection)
        ↓
PoP Grid + Impact Levels
        ↓
COG Tiles + GeoJSON
        ↓
API Endpoints + Web Map
```

## 🔑 Key Features

### Implemented (POC Phase 1)
- ✅ Project structure and configuration
- ✅ FastAPI skeleton with mock endpoints
- ✅ MapLibre GL JS web interface
- ✅ Timeline slider for forecast lead times
- ✅ Impact level legend and visualization
- ✅ Docker Compose setup
- ✅ Environment configuration (.env)
- ✅ Logging utilities
- ✅ Geospatial utilities
- ✅ GPM fetcher skeleton

### To Be Implemented (Phases 2-8)
- ⏳ NASA Earthdata authentication
- ⏳ GPM IMERG data download and parsing
- ⏳ MERRA-2 climatology integration
- ⏳ Bias correction algorithms
- ⏳ Nowcast ML model training
- ⏳ Real-time inference pipeline
- ⏳ COG tile generation and serving
- ⏳ Widget embedding functionality
- ⏳ Automated testing suite
- ⏳ Demo video (≤30s)
- ⏳ Deployment to cloud platform

## 📅 Development Timeline

**POC Target**: 14 days (2 weeks)

| Phase | Duration | Status |
|-------|----------|--------|
| 1. Setup & Infrastructure | 1 day | ✅ Complete |
| 2. NASA Data Integration | 2-3 days | ⏳ Next |
| 3. Model Development | 3-4 days | ⏳ Pending |
| 4. API Backend | 2-3 days | 🚧 In Progress |
| 5. Frontend | 2-3 days | 🚧 In Progress |
| 6. Testing & Validation | 1-2 days | ⏳ Pending |
| 7. Demo & Documentation | 1-2 days | ⏳ Pending |
| 8. Submission | 1 day | ⏳ Pending |

## 🎯 Success Criteria

1. **Functional POC**: Working demo with real or sample NASA data
2. **API Endpoints**: At least `/nowcast/current` and `/nowcast/location` functional
3. **Web Interface**: Interactive map showing PoP with timeline control
4. **Documentation**: Complete README, API docs, and setup instructions
5. **Demo Video**: 30-second video demonstrating key features
6. **Submission**: Complete Space Apps 2024 submission form

## 🔧 Quick Start Commands

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with credentials

# Development (Docker)
docker-compose up -d

# Development (Local)
# Terminal 1: API
uvicorn api.main:app --reload --port 8000

# Terminal 2: Frontend
cd frontend && python -m http.server 3000

# Access
# Web App: http://localhost:3000
# API Docs: http://localhost:8000/docs
```

## 📝 Configuration

**Area of Interest (AOI)**:
- Region: São José do Rio Preto, SP, Brazil
- Bounds: -49.7°W to -49.1°W, -21.3°S to -20.8°S
- Center: -49.4°W, -21.05°S

**Forecast Configuration**:
- Lead Times: 0h, 2h, 4h, 6h
- Resolution: 0.1° (~10km at equator)
- Update Interval: 30 minutes

**Impact Thresholds**:
- Light: 0.1 - 2.5 mm/hr
- Moderate: 2.5 - 10 mm/hr
- Heavy: > 10 mm/hr

## 🧪 Testing Strategy

1. **Unit Tests**: Individual functions and utilities
2. **Integration Tests**: End-to-end data pipeline
3. **API Tests**: Endpoint validation
4. **Frontend Tests**: UI interaction tests
5. **Performance Tests**: API response times, tile loading

**Target Coverage**: >80%

## 📚 Documentation

- **README.md**: User-facing documentation
- **TODO.md**: Detailed development roadmap with checkboxes
- **CONTRIBUTING.md**: Contribution guidelines
- **API Docs**: Auto-generated OpenAPI (FastAPI /docs)
- **.claude/**: AI-assisted research and planning notes

## 🤖 AI Usage

This project uses AI assistance for:
- Code scaffolding and boilerplate generation
- Documentation drafting (human-reviewed)
- Development planning and task breakdown
- Utility function suggestions

**All AI contributions are documented and reviewed.**

## 🚀 Next Steps

1. **NASA Authentication**: Setup `.netrc` for Earthdata login
2. **Data Fetcher**: Implement actual GPM IMERG download
3. **Data Processing**: Parse HDF5, crop to AOI, convert to NetCDF
4. **Model Training**: Collect historical data, train baseline model
5. **API Integration**: Connect real data to endpoints
6. **Frontend Updates**: Replace mock data with API calls

## 📞 Contact

- **Repository**: https://github.com/YOUR-ORG/chuva-certa
- **Issues**: https://github.com/YOUR-ORG/chuva-certa/issues
- **Space Apps**: https://www.spaceappschallenge.org/

---

**ChuvaCerta** - Transforming NASA data into hyperlocal rain forecasts 🌧️✨

*Last Updated: 2025-10-05*
*AI-Assisted Planning: Claude Code*
