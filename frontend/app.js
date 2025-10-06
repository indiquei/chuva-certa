/**
 * ChuvaCerta - Main Application JavaScript
 *
 * Handles map initialization, API communication, and UI interactions.
 */

// ========================================
// Configuration
// ========================================

const CONFIG = {
    API_BASE_URL: 'http://localhost:8000',
    MAP_CENTER: [-49.4, -21.05], // [lon, lat] for São José do Rio Preto
    MAP_ZOOM: 10,
    UPDATE_INTERVAL: 300000, // 5 minutes in milliseconds
};

// ========================================
// Global State
// ========================================

let map;
let currentLeadTime = 0;
let apiConfig = null;
let updateTimer = null;

// ========================================
// Map Initialization
// ========================================

/**
 * Initialize MapLibre map
 */
function initMap() {
    map = new maplibregl.Map({
        container: 'map',
        style: {
            version: 8,
            sources: {
                'osm': {
                    type: 'raster',
                    tiles: [
                        'https://a.tile.openstreetmap.org/{z}/{x}/{y}.png',
                        'https://b.tile.openstreetmap.org/{z}/{x}/{y}.png',
                        'https://c.tile.openstreetmap.org/{z}/{x}/{y}.png'
                    ],
                    tileSize: 256,
                    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                }
            },
            layers: [
                {
                    id: 'osm',
                    type: 'raster',
                    source: 'osm',
                    minzoom: 0,
                    maxzoom: 19
                }
            ]
        },
        center: CONFIG.MAP_CENTER,
        zoom: CONFIG.MAP_ZOOM
    });

    // Add navigation controls
    map.addControl(new maplibregl.NavigationControl(), 'top-right');

    // Add scale control
    map.addControl(new maplibregl.ScaleControl({
        maxWidth: 100,
        unit: 'metric'
    }), 'bottom-right');

    // Map event handlers
    map.on('load', onMapLoad);
    map.on('click', onMapClick);
    map.on('mousemove', onMapHover);
}

/**
 * Handle map load event
 */
async function onMapLoad() {
    console.log('Map loaded');

    // Fetch API configuration
    await fetchAPIConfig();

    // Load initial nowcast data
    await loadNowcastData(currentLeadTime);

    // Setup auto-update
    setupAutoUpdate();

    // Hide loading overlay
    hideLoading();
}

/**
 * Handle map click events
 */
async function onMapClick(e) {
    const { lng, lat } = e.lngLat;

    console.log(`Map clicked at: ${lat.toFixed(4)}, ${lng.toFixed(4)}`);

    // Query nowcast for this location
    await queryLocationNowcast(lat, lng, currentLeadTime);
}

/**
 * Handle map hover events
 */
function onMapHover(e) {
    // TODO: Show cursor tooltip with PoP value
}

// ========================================
// API Communication
// ========================================

/**
 * Fetch API configuration
 */
async function fetchAPIConfig() {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/api/v1/config`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        apiConfig = await response.json();
        console.log('API Config loaded:', apiConfig);

        // Update map center if configured
        if (apiConfig.aoi && apiConfig.aoi.center) {
            map.flyTo({
                center: apiConfig.aoi.center,
                zoom: apiConfig.aoi.initial_zoom || CONFIG.MAP_ZOOM
            });
        }

    } catch (error) {
        console.error('Error fetching API config:', error);
        showError('Erro ao carregar configuração da API');
    }
}

/**
 * Load nowcast data for a specific lead time
 */
async function loadNowcastData(leadTime) {
    showLoading();

    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/api/v1/nowcast/current`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        console.log('Nowcast data loaded:', data);

        // Update map with nowcast data
        updateMapLayers(data);

        // Update last update time
        updateLastUpdateTime(data.metadata.timestamp);

    } catch (error) {
        console.error('Error loading nowcast data:', error);
        showError('Erro ao carregar dados de previsão');
    } finally {
        hideLoading();
    }
}

/**
 * Query nowcast for a specific location
 */
async function queryLocationNowcast(lat, lon, leadTime) {
    try {
        const response = await fetch(
            `${CONFIG.API_BASE_URL}/api/v1/nowcast/location?lat=${lat}&lon=${lon}&lead_time=${leadTime}`
        );

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        console.log('Location nowcast:', data);

        // Show location info panel
        showLocationInfo(data);

    } catch (error) {
        console.error('Error querying location nowcast:', error);
        showError('Erro ao consultar previsão para localização');
    }
}

// ========================================
// Map Layer Management
// ========================================

/**
 * Update map layers with nowcast data
 */
function updateMapLayers(nowcastData) {
    // Remove existing nowcast layer if present
    if (map.getLayer('nowcast-points')) {
        map.removeLayer('nowcast-points');
    }

    if (map.getSource('nowcast')) {
        map.removeSource('nowcast');
    }

    // Add nowcast data as GeoJSON source
    map.addSource('nowcast', {
        type: 'geojson',
        data: nowcastData
    });

    // Add circle layer for PoP visualization
    map.addLayer({
        id: 'nowcast-points',
        type: 'circle',
        source: 'nowcast',
        paint: {
            'circle-radius': [
                'interpolate',
                ['linear'],
                ['zoom'],
                8, 5,
                12, 15
            ],
            'circle-color': [
                'interpolate',
                ['linear'],
                ['get', 'pop'],
                0, '#e3f2fd',
                0.25, '#64b5f6',
                0.5, '#1976d2',
                0.75, '#0d47a1',
                1, '#01579b'
            ],
            'circle-opacity': 0.7,
            'circle-stroke-color': '#ffffff',
            'circle-stroke-width': 1
        }
    });

    console.log('Map layers updated');
}

// ========================================
// UI Event Handlers
// ========================================

/**
 * Handle timeline slider change
 */
document.getElementById('lead-time-slider').addEventListener('input', (e) => {
    const leadTime = parseInt(e.target.value);
    currentLeadTime = leadTime;

    // Update display
    const timeLabels = ['Agora (0h)', '+2 horas', '+4 horas', '+6 horas'];
    const index = leadTime / 2;
    document.getElementById('selected-time').textContent = timeLabels[index];

    // Reload nowcast data
    loadNowcastData(leadTime);
});

/**
 * Handle refresh button click
 */
document.getElementById('refresh-btn').addEventListener('click', () => {
    console.log('Manual refresh triggered');
    loadNowcastData(currentLeadTime);
});

/**
 * Handle close location info button
 */
document.getElementById('close-info').addEventListener('click', () => {
    hideLocationInfo();
});

// ========================================
// UI Helper Functions
// ========================================

/**
 * Show loading overlay
 */
function showLoading() {
    document.getElementById('loading-overlay').classList.remove('hidden');
}

/**
 * Hide loading overlay
 */
function hideLoading() {
    document.getElementById('loading-overlay').classList.add('hidden');
}

/**
 * Show location info panel with data
 */
function showLocationInfo(data) {
    const panel = document.getElementById('location-info');
    const forecast = data.forecast;

    // Update values
    document.getElementById('location-name').textContent =
        `Lat: ${data.location.lat.toFixed(4)}, Lon: ${data.location.lon.toFixed(4)}`;

    document.getElementById('pop-value').textContent =
        `${(forecast.pop * 100).toFixed(0)}%`;

    document.getElementById('impact-value').textContent =
        capitalize(forecast.impact_level);

    document.getElementById('intensity-value').textContent =
        `${forecast.expected_intensity_mm_hr.toFixed(1)} mm/h`;

    document.getElementById('coords-value').textContent =
        `${data.location.lat.toFixed(4)}, ${data.location.lon.toFixed(4)}`;

    // Show panel
    panel.classList.remove('hidden');
}

/**
 * Hide location info panel
 */
function hideLocationInfo() {
    document.getElementById('location-info').classList.add('hidden');
}

/**
 * Update last update time display
 */
function updateLastUpdateTime(timestamp) {
    const date = new Date(timestamp);
    const formatted = date.toLocaleString('pt-BR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });

    document.getElementById('last-update').textContent = formatted;
}

/**
 * Show error message
 */
function showError(message) {
    console.error(message);
    // TODO: Implement error toast notification
    alert(message);
}

/**
 * Capitalize first letter of string
 */
function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}

// ========================================
// Auto-Update
// ========================================

/**
 * Setup automatic data refresh
 */
function setupAutoUpdate() {
    // Clear existing timer if any
    if (updateTimer) {
        clearInterval(updateTimer);
    }

    // Setup new timer
    updateTimer = setInterval(() => {
        console.log('Auto-update triggered');
        loadNowcastData(currentLeadTime);
    }, CONFIG.UPDATE_INTERVAL);

    console.log(`Auto-update enabled (every ${CONFIG.UPDATE_INTERVAL / 1000}s)`);
}

// ========================================
// Application Initialization
// ========================================

/**
 * Initialize application on DOM load
 */
document.addEventListener('DOMContentLoaded', () => {
    console.log('ChuvaCerta initializing...');

    // Initialize map
    initMap();

    console.log('ChuvaCerta initialized');
});

/**
 * Cleanup on page unload
 */
window.addEventListener('beforeunload', () => {
    if (updateTimer) {
        clearInterval(updateTimer);
    }
});
