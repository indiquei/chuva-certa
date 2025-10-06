# ChuvaCerta - Development Roadmap (POC)

**Project**: Hyperlocal Rain Nowcasting for São José do Rio Preto
**Challenge**: NASA Space Apps 2024 - "Will It Rain On My Parade?"
**Status**: Planning Phase
**Last Updated**: 2025-10-05

---

## 📋 Overview

Transform NASA open data into hyperlocal rain nowcasts (0-6 hours) for São José do Rio Preto and nearby towns using GPM IMERG V07, MERRA-2 climatology, and a lightweight ML model.

**Core Components**:
- Data Pipeline (NASA GPM IMERG + MERRA-2)
- ML Model (trend + advection + logistic regression)
- REST API (FastAPI)
- Interactive Web Map (MapLibre GL JS)
- Embeddable Widget

---

## 🎯 Phase 1: Project Setup & Infrastructure

### 1.1 Environment Setup
- [ ] Create project structure (src/, data/, api/, frontend/, notebooks/, tests/)
- [ ] Setup Python virtual environment (Python 3.10+)
- [ ] Create `requirements.txt` with core dependencies:
  - xarray, rioxarray, numpy, pandas
  - scikit-learn, scipy
  - fastapi, uvicorn, pydantic
  - titiler, rio-cogeo
  - requests, aiohttp (NASA API access)
- [ ] Create `docker-compose.yml` for development environment
- [ ] Setup `.env.example` for configuration (NASA Earthdata credentials, AOI bounds)
- [ ] Create `.gitignore` (data/, .env, __pycache__, etc.)

### 1.2 Documentation Foundation
- [ ] Create README.md with project description and setup instructions
- [ ] Create CONTRIBUTING.md with development guidelines
- [ ] Create LICENSE file (choose appropriate open-source license)
- [ ] Setup `.claude/` folder for AI-assisted documentation

### 1.3 Version Control
- [ ] Initialize git repository
- [ ] Create initial commit with project structure
- [ ] Setup branch strategy (main, develop, feature/*)

**Deliverable**: Working development environment with all dependencies installed

---

## 🛰️ Phase 2: NASA Data Integration

### 2.1 NASA Earthdata Access
- [ ] Create NASA Earthdata account and get credentials
- [ ] Setup `.netrc` file for authentication
- [ ] Test GES DISC API access with simple query
- [ ] Document authentication process in `.claude/nasa-auth-guide.md`

### 2.2 GPM IMERG Data Pipeline
- [ ] Define Area of Interest (AOI) for São José do Rio Preto region
  - Coordinates: ~20.8°S - 21.3°S, 49.1°W - 49.7°W
- [ ] Implement GPM IMERG V07 data fetcher:
  - [ ] `src/data/gpm_fetcher.py` - Download IMERG Early/Late Run
  - [ ] Handle 30-minute temporal resolution
  - [ ] Crop to AOI bounds
  - [ ] Cache locally in NetCDF format
- [ ] Create data validation utilities:
  - [ ] Check for missing timestamps
  - [ ] Validate precipitation values (0-max mm/hr)
  - [ ] Quality flag filtering

### 2.3 MERRA-2 Climatology
- [ ] Implement MERRA-2 data fetcher:
  - [ ] `src/data/merra2_fetcher.py` - Download M2TMNXFLX monthly data
  - [ ] Extract climatology statistics for local bias correction
  - [ ] Create monthly precipitation climatology grid
- [ ] Build bias correction module:
  - [ ] Compare IMERG vs MERRA-2 climatology
  - [ ] Calculate local multiplicative bias factors
  - [ ] Apply bias correction to real-time IMERG

### 2.4 Data Processing Pipeline
- [ ] Create `src/data/processor.py`:
  - [ ] Load and aggregate recent IMERG data (last 3-6 hours)
  - [ ] Resample to target spatial resolution (0.1° or finer)
  - [ ] Calculate temporal trends and features
  - [ ] Export to Cloud-Optimized GeoTIFF (COG)

**Deliverable**: Automated pipeline that fetches, processes, and caches NASA data

---

## 🧠 Phase 3: Nowcasting Model Development

### 3.1 Feature Engineering
- [ ] Create `src/model/features.py`:
  - [ ] Recent precipitation trend (last 1-3 hours)
  - [ ] Spatial gradients (advection estimation)
  - [ ] Temporal rate of change
  - [ ] Climatological baseline for time/location
- [ ] Create training dataset:
  - [ ] Historical IMERG data (2-3 months minimum)
  - [ ] Label creation: precipitation > threshold in next 0-6 hours
  - [ ] Train/validation/test split (temporal)

### 3.2 Model Training
- [ ] Implement baseline logistic regression model:
  - [ ] `src/model/nowcast_model.py`
  - [ ] Features → Probability of Precipitation (PoP)
  - [ ] Separate models for different lead times (0-2h, 2-4h, 4-6h)
- [ ] Implement simple advection model:
  - [ ] Estimate motion vectors from recent frames
  - [ ] Extrapolate precipitation echoes forward
- [ ] Combine statistical + advection approaches:
  - [ ] Weighted ensemble for final PoP
- [ ] Model validation:
  - [ ] Calculate metrics: Brier Score, ROC-AUC, reliability diagrams
  - [ ] Validate on hold-out period

### 3.3 Impact Level Classification
- [ ] Define impact thresholds:
  - Light: 0.1-2.5 mm/hr
  - Moderate: 2.5-10 mm/hr
  - Heavy: >10 mm/hr
- [ ] Create impact classification logic:
  - [ ] Map PoP + expected intensity → impact level
  - [ ] Create color scheme for visualization

### 3.4 Model Artifacts
- [ ] Save trained model artifacts:
  - [ ] Serialized scikit-learn models (.pkl)
  - [ ] Model metadata and performance metrics
  - [ ] Feature importance documentation
- [ ] Create inference module:
  - [ ] `src/model/inference.py` - Real-time prediction pipeline
  - [ ] Load model, process features, generate PoP grid

**Deliverable**: Trained nowcasting model with validated performance metrics

---

## 🔌 Phase 4: API Backend Development

### 4.1 FastAPI Application Setup
- [ ] Create `api/main.py` with FastAPI app
- [ ] Setup CORS middleware for web access
- [ ] Create health check endpoint `/health`
- [ ] Setup logging and error handling

### 4.2 Core API Endpoints
- [ ] `GET /api/v1/nowcast/current` - Latest PoP forecast
  - Return: GeoJSON with PoP values per grid cell
  - Include: timestamp, lead_time, impact_level
- [ ] `GET /api/v1/nowcast/timeline` - Forecast timeline (0-6h)
  - Return: Array of forecasts at different lead times
- [ ] `GET /api/v1/nowcast/location` - PoP for specific lat/lon
  - Query params: lat, lon, lead_time
  - Return: PoP value + impact level
- [ ] `GET /api/v1/impact/map` - Impact level grid (for visualization)
  - Return: Categorical map (light/moderate/heavy)

### 4.3 COG Tiling Service
- [ ] Integrate TiTiler:
  - [ ] Setup TiTiler factory for COG serving
  - [ ] Create dynamic tile endpoint: `/tiles/{z}/{x}/{y}.png`
  - [ ] Apply color ramps based on PoP or impact level
- [ ] Optimize tile generation:
  - [ ] Caching strategy for static tiles
  - [ ] Pre-generate tiles for latest forecast

### 4.4 API Documentation
- [ ] Generate OpenAPI schema (automatic with FastAPI)
- [ ] Add endpoint descriptions and examples
- [ ] Create Postman/Insomnia collection for testing
- [ ] Document rate limits and usage guidelines

### 4.5 Background Processing
- [ ] Create scheduled task runner:
  - [ ] Periodic data fetch (every 30 min for IMERG Early)
  - [ ] Trigger model inference on new data
  - [ ] Update COG tiles
- [ ] Implement task queue (optional: Celery or APScheduler)

**Deliverable**: REST API serving real-time nowcast data with tiling service

---

## 🗺️ Phase 5: Frontend Web Application

### 5.1 Web App Structure
- [ ] Create `frontend/` directory structure:
  - `index.html`, `styles.css`, `app.js`
  - `components/` for modular JS
- [ ] Setup build process (optional: Vite/Webpack for bundling)
- [ ] Create responsive layout:
  - Header with project title and info
  - Main map container (full-height)
  - Sidebar with timeline and legend
  - Footer with credits and links

### 5.2 MapLibre GL JS Integration
- [ ] Initialize MapLibre map:
  - [ ] Center on São José do Rio Preto
  - [ ] Setup base layer (OpenStreetMap or MapLibre)
  - [ ] Add zoom/pan controls
- [ ] Add nowcast tile layer:
  - [ ] Fetch tiles from API `/tiles/` endpoint
  - [ ] Apply transparency for overlay
  - [ ] Add layer toggle control
- [ ] Add municipal boundaries:
  - [ ] Load GeoJSON from IBGE data
  - [ ] Style boundary lines
  - [ ] Add labels for cities/neighborhoods

### 5.3 Interactive Features
- [ ] Click/hover tooltips:
  - [ ] Show PoP percentage on hover
  - [ ] Display impact level and timestamp
  - [ ] Show location name if available
- [ ] Timeline slider:
  - [ ] Control to select forecast lead time (0-6h)
  - [ ] Update map layer on slider change
  - [ ] Display current selection time
- [ ] Legend:
  - [ ] Color scale for PoP (0-100%)
  - [ ] Impact level indicators (light/moderate/heavy)
  - [ ] Last update timestamp

### 5.4 Embeddable Widget
- [ ] Create standalone widget version:
  - [ ] `frontend/widget/embed.html` - Lightweight iframe-able version
  - [ ] Minimal UI (just map + legend)
  - [ ] URL parameters for customization (lat, lon, zoom)
- [ ] Widget integration guide:
  - [ ] Example HTML snippet for embedding
  - [ ] Sizing and styling options
  - [ ] Documentation in README

### 5.5 Performance & UX
- [ ] Optimize tile loading:
  - [ ] Preload tiles for current view
  - [ ] Show loading indicators
- [ ] Error handling:
  - [ ] Fallback UI if API is unavailable
  - [ ] Retry logic for failed requests
- [ ] Mobile responsiveness:
  - [ ] Touch-friendly controls
  - [ ] Adaptive layout for small screens

**Deliverable**: Interactive web app with map, timeline, and embeddable widget

---

## 🧪 Phase 6: Testing & Validation

### 6.1 Unit Tests
- [ ] Test data fetchers:
  - [ ] Mock NASA API responses
  - [ ] Validate data parsing and error handling
- [ ] Test model inference:
  - [ ] Verify feature calculation
  - [ ] Check output ranges and formats
- [ ] Test API endpoints:
  - [ ] Response schemas
  - [ ] Error cases (404, 500)

### 6.2 Integration Tests
- [ ] End-to-end pipeline test:
  - [ ] Fetch → Process → Model → API → Frontend
  - [ ] Use sample historical data
- [ ] Tile generation test:
  - [ ] Validate COG format
  - [ ] Check tile rendering at different zooms

### 6.3 Performance Testing
- [ ] API response times:
  - [ ] Target: < 500ms for nowcast endpoint
  - [ ] Load test with concurrent requests
- [ ] Tile loading performance:
  - [ ] Measure time-to-interactive for map
  - [ ] Optimize if needed (caching, compression)

### 6.4 User Acceptance Testing
- [ ] Test with sample users:
  - [ ] Event organizers
  - [ ] Farmers/growers
  - [ ] General public
- [ ] Collect feedback on:
  - [ ] Clarity of PoP communication
  - [ ] Usefulness of impact levels
  - [ ] UI/UX improvements

**Deliverable**: Test suite with >80% coverage and validated user experience

---

## 📊 Phase 7: Demo & Documentation

### 7.1 Demo Video (≤30s)
- [ ] Script key points:
  - Problem statement (sudden rain disrupts events/farms)
  - Solution (NASA data → hyperlocal PoP)
  - Demo (show map with real forecast)
  - Impact (reduce cancellations, improve safety)
- [ ] Record screen capture:
  - [ ] Show map loading
  - [ ] Interact with timeline and tooltips
  - [ ] Highlight impact levels
- [ ] Add voiceover (note if AI-generated TTS)
- [ ] Add captions and labels ("AI-generated" watermark if applicable)
- [ ] Upload to YouTube and make public
- [ ] Update submission form with video URL

### 7.2 Project Documentation
- [ ] Update README.md:
  - [ ] Project description and motivation
  - [ ] Architecture diagram
  - [ ] Installation and setup instructions
  - [ ] Usage examples (API, web app, widget)
  - [ ] Credits and data sources
  - [ ] AI usage disclosure
- [ ] Create `ARCHITECTURE.md`:
  - [ ] System design overview
  - [ ] Data flow diagrams
  - [ ] Technology stack details
- [ ] Create `DATA_SOURCES.md`:
  - [ ] List all NASA datasets used
  - [ ] Link to GES DISC pages
  - [ ] License information (ODbL, etc.)
- [ ] API documentation:
  - [ ] Complete OpenAPI docs
  - [ ] Example requests/responses
  - [ ] Integration guide

### 7.3 Code Quality
- [ ] Code review and cleanup:
  - [ ] Remove dead code and debug statements
  - [ ] Add docstrings to all functions
  - [ ] Format with black/autopep8
  - [ ] Lint with flake8/pylint
- [ ] Commit message hygiene:
  - [ ] Note AI assistance where applicable
  - [ ] Clear, descriptive messages

### 7.4 Deployment (Optional for POC)
- [ ] Deploy API to cloud platform:
  - [ ] Options: Heroku, Railway, AWS Lambda, Google Cloud Run
  - [ ] Setup CI/CD pipeline
- [ ] Deploy frontend:
  - [ ] Options: GitHub Pages, Netlify, Vercel
  - [ ] Configure custom domain if available
- [ ] Setup monitoring:
  - [ ] Health checks and uptime monitoring
  - [ ] Error logging (Sentry, LogRocket)

**Deliverable**: Public demo video, complete documentation, deployed POC

---

## 🏁 Phase 8: Submission Preparation

### 8.1 Space Apps Submission Form
- [ ] Summary (50-200 words) - Copy from project description
- [ ] Demo link:
  - [ ] YouTube video (≤30s) OR
  - [ ] Google Slides (≤7 slides)
- [ ] Project links:
  - [ ] GitHub repository (public)
  - [ ] Live demo site (if deployed)
- [ ] Project details:
  - [ ] What it does / how it works
  - [ ] Benefits & impact
  - [ ] Stack (tools & languages)
  - [ ] Creativity highlights
  - [ ] Considerations (bias, latency, accessibility)

### 8.2 Data Attribution
- [ ] NASA Data section:
  - [ ] GPM IMERG V07 links (Early, Late, Final)
  - [ ] MERRA-2 Surface Fluxes link
  - [ ] GEOS-FP link (if used)
  - [ ] Earthdata documentation links
- [ ] Other Data section:
  - [ ] OpenStreetMap (ODbL license)
  - [ ] IBGE municipal boundaries
  - [ ] All code libraries (MapLibre, xarray, etc.)
  - [ ] Any stock images, icons, fonts used

### 8.3 AI Usage Disclosure
- [ ] Document AI assistance:
  - [ ] Text drafting (README, scripts) - note "ChatGPT/Claude assisted"
  - [ ] Code snippets - note in commit messages
  - [ ] Images/B-roll - add "AI-generated" watermark
  - [ ] Voiceover - note in video description
- [ ] Add AI disclosure section to README.md
- [ ] Ensure no NASA logos/insignia in AI-generated assets

### 8.4 Final Checklist
- [ ] All submission fields completed
- [ ] Demo video/slides publicly accessible
- [ ] Repository is public and well-documented
- [ ] All external resources properly attributed
- [ ] AI usage clearly disclosed and labeled
- [ ] Terms and Conditions accepted
- [ ] Originality confirmation checked

**Deliverable**: Complete Space Apps 2024 submission

---

## 📝 Milestones & Timeline (POC - 2 weeks)

| Phase | Duration | Deliverable | Status |
|-------|----------|-------------|--------|
| 1. Setup | 1 day | Dev environment ready | ⏳ Pending |
| 2. Data Integration | 2-3 days | NASA data pipeline | ⏳ Pending |
| 3. Model Development | 3-4 days | Trained nowcast model | ⏳ Pending |
| 4. API Backend | 2-3 days | REST API + tiling | ⏳ Pending |
| 5. Frontend | 2-3 days | Web app + widget | ⏳ Pending |
| 6. Testing | 1-2 days | Test suite | ⏳ Pending |
| 7. Demo & Docs | 1-2 days | Video + documentation | ⏳ Pending |
| 8. Submission | 1 day | Space Apps form | ⏳ Pending |

**Total**: ~14 days (2 weeks intensive development)

---

## 🚀 Quick Start Commands

```bash
# 1. Setup
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# 2. Configure
cp .env.example .env
# Edit .env with your NASA Earthdata credentials

# 3. Run data pipeline
python src/data/gpm_fetcher.py --start-date 2025-10-01 --end-date 2025-10-05

# 4. Train model (after data collection)
python src/model/train.py

# 5. Start API server
uvicorn api.main:app --reload --port 8000

# 6. Open frontend
cd frontend && python -m http.server 3000
# Visit http://localhost:3000
```

---

## 🛠️ Troubleshooting

### Common Issues:
1. **NASA Earthdata 401 Unauthorized**: Check `.netrc` file and credentials
2. **No data for AOI**: Verify lat/lon bounds in config
3. **Model overfitting**: Reduce features or increase regularization
4. **Slow tile rendering**: Enable COG caching, use smaller resolution
5. **CORS errors**: Check FastAPI CORS middleware configuration

---

## 📚 References

- [GPM IMERG Documentation](https://gpm.nasa.gov/data/imerg)
- [MERRA-2 User Guide](https://gmao.gsfc.nasa.gov/pubs/docs/Bosilovich785.pdf)
- [xarray Tutorial](https://tutorial.xarray.dev/)
- [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/)
- [MapLibre GL JS Examples](https://maplibre.org/maplibre-gl-js/docs/examples/)
- [TiTiler Documentation](https://developmentseed.org/titiler/)

---

**Legend**:
- ✅ Completed
- 🚧 In Progress
- ⏳ Pending
- ⚠️ Blocked
- 🔄 Needs Review

---

*ChuvaCerta POC Development Plan - v1.0*
*Last Updated: 2025-10-05*
*AI-Assisted Planning: Claude Code*
