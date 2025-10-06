"""
Geospatial utility functions for ChuvaCerta.

Handles coordinate transformations, bounding box operations, and spatial queries.
"""

from typing import Tuple, List
import numpy as np


def bbox_to_polygon(bbox: Tuple[float, float, float, float]) -> List[List[float]]:
    """
    Convert bounding box to polygon coordinates for GeoJSON.

    Args:
        bbox: Tuple of (min_lon, min_lat, max_lon, max_lat)

    Returns:
        List of coordinate pairs forming a closed polygon
    """
    min_lon, min_lat, max_lon, max_lat = bbox

    return [
        [min_lon, min_lat],
        [max_lon, min_lat],
        [max_lon, max_lat],
        [min_lon, max_lat],
        [min_lon, min_lat]  # Close the polygon
    ]


def point_in_bbox(
    lon: float,
    lat: float,
    bbox: Tuple[float, float, float, float]
) -> bool:
    """
    Check if a point is within a bounding box.

    Args:
        lon: Longitude of the point
        lat: Latitude of the point
        bbox: Tuple of (min_lon, min_lat, max_lon, max_lat)

    Returns:
        True if point is within bbox, False otherwise
    """
    min_lon, min_lat, max_lon, max_lat = bbox

    return (min_lon <= lon <= max_lon) and (min_lat <= lat <= max_lat)


def calculate_distance(
    lon1: float,
    lat1: float,
    lon2: float,
    lat2: float
) -> float:
    """
    Calculate Haversine distance between two points in kilometers.

    Args:
        lon1: Longitude of first point
        lat1: Latitude of first point
        lon2: Longitude of second point
        lat2: Latitude of second point

    Returns:
        Distance in kilometers
    """
    # Convert to radians
    lon1, lat1, lon2, lat2 = map(np.radians, [lon1, lat1, lon2, lat2])

    # Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1

    a = np.sin(dlat / 2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2)**2
    c = 2 * np.arcsin(np.sqrt(a))

    # Earth radius in kilometers
    r = 6371

    return c * r


def grid_to_geojson(
    lons: np.ndarray,
    lats: np.ndarray,
    values: np.ndarray,
    property_name: str = 'value'
) -> dict:
    """
    Convert gridded data to GeoJSON FeatureCollection.

    Args:
        lons: 1D array of longitudes
        lats: 1D array of latitudes
        values: 2D array of values (lat x lon)
        property_name: Name for the property in GeoJSON

    Returns:
        GeoJSON FeatureCollection dict
    """
    features = []

    for i, lat in enumerate(lats):
        for j, lon in enumerate(lons):
            value = float(values[i, j])

            # Skip NaN values
            if np.isnan(value):
                continue

            feature = {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [float(lon), float(lat)]
                },
                "properties": {
                    property_name: value
                }
            }

            features.append(feature)

    return {
        "type": "FeatureCollection",
        "features": features
    }


def create_grid(
    bbox: Tuple[float, float, float, float],
    resolution: float
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Create regular lat/lon grid within a bounding box.

    Args:
        bbox: Tuple of (min_lon, min_lat, max_lon, max_lat)
        resolution: Grid resolution in degrees

    Returns:
        Tuple of (lons, lats) 1D arrays
    """
    min_lon, min_lat, max_lon, max_lat = bbox

    lons = np.arange(min_lon, max_lon + resolution, resolution)
    lats = np.arange(min_lat, max_lat + resolution, resolution)

    return lons, lats


if __name__ == "__main__":
    # Test utilities
    from src.config import AOI_BBOX

    print("Testing geo_utils")
    print("=" * 50)

    # Test bbox_to_polygon
    polygon = bbox_to_polygon(AOI_BBOX)
    print(f"Polygon coordinates: {polygon}")

    # Test point_in_bbox
    test_point = (-49.4, -21.05)  # São José do Rio Preto center
    is_inside = point_in_bbox(test_point[0], test_point[1], AOI_BBOX)
    print(f"Point {test_point} in AOI: {is_inside}")

    # Test distance calculation
    dist = calculate_distance(-49.4, -21.05, -49.3, -21.0)
    print(f"Distance: {dist:.2f} km")

    # Test grid creation
    lons, lats = create_grid(AOI_BBOX, 0.1)
    print(f"Grid size: {len(lons)} x {len(lats)} = {len(lons) * len(lats)} cells")
