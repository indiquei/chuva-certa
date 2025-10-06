"""
GPM IMERG data fetcher for ChuvaCerta.

Downloads and processes NASA GPM IMERG V07 precipitation data
from GES DISC using Earthdata authentication.
"""

import requests
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Tuple
import warnings

from src.config import (
    NASA_EARTHDATA_USERNAME,
    NASA_EARTHDATA_PASSWORD,
    IMERG_PRODUCT,
    IMERG_VERSION,
    DATA_RAW_DIR,
    AOI_BBOX
)
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class GPMFetcher:
    """
    Fetches GPM IMERG precipitation data from NASA GES DISC.

    Handles authentication, data download, and local caching.
    """

    BASE_URL = "https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3"

    def __init__(
        self,
        username: Optional[str] = None,
        password: Optional[str] = None,
        cache_dir: Optional[Path] = None
    ):
        """
        Initialize GPM data fetcher.

        Args:
            username: NASA Earthdata username (defaults to config)
            password: NASA Earthdata password (defaults to config)
            cache_dir: Directory for cached data (defaults to config)
        """
        self.username = username or NASA_EARTHDATA_USERNAME
        self.password = password or NASA_EARTHDATA_PASSWORD
        self.cache_dir = cache_dir or DATA_RAW_DIR

        # Validate credentials
        if not self.username or not self.password:
            raise ValueError(
                "NASA Earthdata credentials not provided. "
                "Set NASA_EARTHDATA_USERNAME and NASA_EARTHDATA_PASSWORD in .env file."
            )

        # Ensure cache directory exists
        self.cache_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"GPMFetcher initialized with cache: {self.cache_dir}")

    def build_url(self, date: datetime) -> str:
        """
        Build GES DISC URL for a specific date and product.

        Args:
            date: Date for which to fetch data

        Returns:
            Full URL to the data file
        """
        # IMERG file naming convention:
        # 3B-HHR-E.MS.MRG.3IMERG.YYYYMMDD-S000000-E002959.0000.V07B.HDF5

        year = date.strftime("%Y")
        month = date.strftime("%m")
        day = date.strftime("%d")

        # Construct path
        # Example: GPM_L3/GPM_3IMERGHHE.07/2025/001/
        product_dir = f"GPM_{IMERG_PRODUCT}.{IMERG_VERSION}"
        date_path = f"{year}/{date.timetuple().tm_yday:03d}"

        url = f"{self.BASE_URL}/{product_dir}/{date_path}/"

        return url

    def fetch_data(
        self,
        start_date: datetime,
        end_date: Optional[datetime] = None,
        bbox: Optional[Tuple[float, float, float, float]] = None
    ) -> list:
        """
        Fetch GPM IMERG data for a date range.

        Args:
            start_date: Start date for data retrieval
            end_date: End date (defaults to start_date)
            bbox: Bounding box (min_lon, min_lat, max_lon, max_lat)
                  Defaults to AOI_BBOX from config

        Returns:
            List of downloaded file paths
        """
        if end_date is None:
            end_date = start_date

        bbox = bbox or AOI_BBOX

        logger.info(f"Fetching GPM IMERG data from {start_date} to {end_date}")
        logger.info(f"Bounding box: {bbox}")

        downloaded_files = []

        # TODO: Implement actual GES DISC API access
        # This requires:
        # 1. Setup .netrc or session authentication
        # 2. Query GES DISC for available files
        # 3. Download HDF5 files
        # 4. Extract and crop to bbox
        # 5. Convert to NetCDF or COG format

        logger.warning("GPM data fetching not yet implemented - returning mock data")

        # For now, create a placeholder file
        mock_file = self.cache_dir / f"imerg_mock_{start_date.strftime('%Y%m%d')}.nc"
        mock_file.touch()

        downloaded_files.append(mock_file)

        return downloaded_files

    def get_latest(
        self,
        bbox: Optional[Tuple[float, float, float, float]] = None
    ) -> Optional[Path]:
        """
        Fetch the latest available IMERG data.

        Args:
            bbox: Bounding box for spatial subsetting

        Returns:
            Path to downloaded file, or None if unavailable
        """
        # IMERG Early Run has ~4-hour latency
        # Query for data from 6 hours ago to be safe
        target_date = datetime.utcnow() - timedelta(hours=6)

        logger.info(f"Fetching latest IMERG data (target: {target_date})")

        files = self.fetch_data(target_date, bbox=bbox)

        return files[0] if files else None


def main():
    """
    Example usage and testing.
    """
    import argparse

    parser = argparse.ArgumentParser(description="Fetch GPM IMERG data")
    parser.add_argument(
        '--start-date',
        type=str,
        required=True,
        help='Start date (YYYY-MM-DD)'
    )
    parser.add_argument(
        '--end-date',
        type=str,
        help='End date (YYYY-MM-DD), defaults to start-date'
    )

    args = parser.parse_args()

    # Parse dates
    start_date = datetime.strptime(args.start_date, '%Y-%m-%d')
    end_date = datetime.strptime(args.end_date, '%Y-%m-%d') if args.end_date else start_date

    # Create fetcher
    fetcher = GPMFetcher()

    # Fetch data
    files = fetcher.fetch_data(start_date, end_date)

    print("\nDownloaded files:")
    for f in files:
        print(f"  - {f}")


if __name__ == "__main__":
    main()
