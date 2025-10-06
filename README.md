# 🌧️ ChuvaCerta

**Hyperlocal Rain Nowcasting for São José do Rio Preto**

[![NASA Space Apps 2024](https://img.shields.io/badge/NASA-Space%20Apps%202024-blue)](https://www.spaceappschallenge.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)

---

## 🎯 Overview

**ChuvaCerta** transforms NASA open data into hyperlocal rain nowcasts (0-6 hour forecasts) for São José do Rio Preto and nearby towns in Brazil. We address the **"Will It Rain On My Parade?"** challenge by estimating probability of precipitation (PoP) at neighborhood scale, enabling event organizers, farmers, and residents to make faster, safer decisions.

### Why It Matters

Sudden rain disrupts:
- 🎪 **Outdoor events** - Concerts, festivals, markets, sports
- 🌾 **Agriculture** - Planting, harvesting, spraying operations
- 🚧 **Infrastructure** - Construction, maintenance work
- 👨‍👩‍👧 **Daily life** - Commuting, outdoor activities

**ChuvaCerta** helps reduce cancellations, improve safety, and minimize losses by providing actionable, hyperlocal rain forecasts.

---

## 🛰️ How It Works

```
NASA GPM IMERG V07    →  Crop to AOI  →  Extract Features  →  Nowcast Model
(30-min precip data)     (SJRP region)    (trend, advection)    (PoP + Impact)
                                                                       ↓
MERRA-2 Climatology   →  Bias Correction                         GeoTIFF Tiles
(monthly reference)      (local calibration)                           ↓
                                                                  Web Map + API
```

### Key Components

1. **Data Pipeline**: Ingests GPM IMERG V07 near-real-time precipitation and MERRA-2 climatology
2. **Nowcast Model**: Lightweight logistic regression + advection model for short-range PoP
3. **Impact Levels**: Categorizes rain as Light (<2.5mm/hr), Moderate (2.5-10mm/hr), or Heavy (>10mm/hr)
4. **Web Application**: Interactive MapLibre GL map with timeline slider and tooltips
5. **REST API**: Programmatic access to forecast data in GeoJSON and tile formats
6. **Embeddable Widget**: Iframe-ready version for event websites

---

## 📊 Technology Stack

| Layer | Technologies |
|-------|-------------|
| **Data** | xarray, rioxarray, numpy, pandas |
| **Geospatial** | rasterio, geopandas, pyproj |
| **ML Model** | scikit-learn, scipy |
| **API** | FastAPI, uvicorn, pydantic |
| **Tiles** | TiTiler, rio-cogeo |
| **Frontend** | MapLibre GL JS, vanilla JavaScript |
| **Infrastructure** | Docker, Redis, nginx |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Docker & Docker Compose (optional but recommended)
- NASA Earthdata account ([register here](https://urs.earthdata.nasa.gov/users/new))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR-ORG/chuva-certa.git
   cd chuva-certa
   ```

2. **Setup environment**
   ```bash
   # Create virtual environment
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate

   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Configure credentials**
   ```bash
   # Copy environment template
   cp .env.example .env

   # Edit .env and add your NASA Earthdata credentials
   nano .env
   ```

4. **Run with Docker (recommended)**
   ```bash
   docker-compose up -d
   ```

   **Or run locally:**
   ```bash
   # Terminal 1: Start API
   uvicorn api.main:app --reload --port 8000

   # Terminal 2: Serve frontend
   cd frontend && python -m http.server 3000
   ```

5. **Access the app**
   - Web App: http://localhost:3000
   - API Docs: http://localhost:8000/docs

---

## 📖 Usage

### Web Application

1. Open http://localhost:3000
2. View current rain nowcast on the map
3. Use timeline slider to see forecasts for 2h, 4h, 6h ahead
4. Hover over map for PoP percentage and impact level
5. Click locations for detailed information

### API Endpoints

```bash
# Get current nowcast (GeoJSON)
curl http://localhost:8000/api/v1/nowcast/current

# Get PoP for specific location
curl "http://localhost:8000/api/v1/nowcast/location?lat=-21.05&lon=-49.4&lead_time=2"

# Get forecast timeline
curl http://localhost:8000/api/v1/nowcast/timeline

# Tile endpoint (for custom maps)
http://localhost:8000/tiles/{z}/{x}/{y}.png
```

See full API documentation at http://localhost:8000/docs

### Embeddable Widget

```html
<iframe
  src="http://localhost:3000/widget/embed.html?lat=-21.05&lon=-49.4&zoom=11"
  width="600"
  height="400"
  frameborder="0">
</iframe>
```

---

## 🗺️ Data Sources

### NASA Data

- **[GPM IMERG V07](https://gpm.nasa.gov/data/imerg)** - Global Precipitation Measurement, Integrated Multi-satellitE Retrievals
  - Early Run (30-min latency): https://disc.gsfc.nasa.gov/datasets/GPM_3IMERGHHE_07/summary
  - Late Run (12-hour latency): https://disc.gsfc.nasa.gov/datasets/GPM_3IMERGHHL_07/summary
  - Final Run (3-month latency): https://disc.gsfc.nasa.gov/datasets/GPM_3IMERGHH_07/summary

- **[MERRA-2](https://gmao.gsfc.nasa.gov/reanalysis/MERRA-2/)** - Modern-Era Retrospective analysis for Research and Applications, Version 2
  - Surface Fluxes (M2TMNXFLX): https://disc.gsfc.nasa.gov/datasets/M2TMNXFLX_5.12.4/summary

- **[GEOS-FP](https://gmao.gsfc.nasa.gov/gmao-products/geos-fp)** (optional) - Goddard Earth Observing System Forward Processing

### Other Data

- **[OpenStreetMap](https://www.openstreetmap.org/)** (ODbL) - Base map cartography
- **[IBGE](https://www.ibge.gov.br/)** - Brazilian municipal and census boundaries
- All open-source libraries listed in `requirements.txt`

See [DATA_SOURCES.md](DATA_SOURCES.md) for complete attribution.

---

## 🏗️ Architecture

```
┌─────────────────┐
│  NASA APIs      │
│  (GPM, MERRA-2) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐       ┌──────────────┐
│ Data Pipeline   │──────▶│ Redis Cache  │
│ (src/data/)     │       └──────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐       ┌──────────────┐
│ Nowcast Model   │──────▶│ Model Store  │
│ (src/model/)    │       │  (.pkl)      │
└────────┬────────┘       └──────────────┘
         │
         ▼
┌─────────────────┐
│  FastAPI        │◀────── Client Requests
│  (api/)         │
└────────┬────────┘
         │
         ├──────▶ GeoJSON Endpoints
         ├──────▶ Tile Server (TiTiler)
         └──────▶ WebSocket (live updates)
                     │
                     ▼
              ┌──────────────┐
              │  Frontend    │
              │  (MapLibre)  │
              └──────────────┘
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed design.

---

## 🤖 AI Usage Disclosure

This project used AI assistively per NASA Space Apps guidelines:

- **Text Drafting**: ChatGPT/Claude assisted with README, documentation, and code comments (all reviewed and edited by humans)
- **Code Snippets**: AI-generated utility functions (noted in commit messages, all tested and validated)
- **Planning**: AI helped structure development roadmap and task breakdown
- **Voiceover** (if applicable): AI-generated TTS noted in video description

**No AI-generated content includes NASA logos or insignia.**
**All AI assistance is documented and labeled appropriately.**

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov=api --cov-report=html

# Run specific test module
pytest tests/test_gpm_fetcher.py
```

---

## 📝 Development Roadmap

See [TODO.md](TODO.md) for detailed development plan and progress tracking.

**Current Status**: 🏗️ Phase 1 - Project Setup

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

---

## 👥 Team

- **[Your Name]** - Lead Developer
- **[Team Members]** - Contributors

**Space Apps Challenge 2024** - São José do Rio Preto, Brazil

---

## 🙏 Acknowledgments

- NASA for providing open access to GPM IMERG and MERRA-2 data
- Space Apps Challenge organizers
- Open-source community for amazing tools and libraries

---

## 📞 Contact

- **Project Repository**: https://github.com/YOUR-ORG/chuva-certa
- **Demo Video**: https://www.youtube.com/watch?v=REPLACE_WITH_YOUR_LINK
- **Issues**: https://github.com/YOUR-ORG/chuva-certa/issues

---

**ChuvaCerta** - *Porque saber se vai chover faz toda a diferença* 🌧️✨

*Built with NASA data, open-source tools, and community spirit.*
