
import pandas as pd
from math import radians, sin, cos, sqrt, atan2

from detection.common import create_alert
from config.settings import (
    LOCATION_WINDOW_MINUTES,
    LOCATION_DISTANCE_LIMIT_KM
)


# City coordinates: latitude, longitude
CITY_COORDINATES = {
    "pune": (18.5204, 73.8567),
    "mumbai": (19.0760, 72.8777),
    "nashik": (19.9975, 73.7898),
    "nagpur": (21.1458, 79.0882),
    "delhi": (28.6139, 77.2090),
    "bengaluru": (12.9716, 77.5946),
    "bangalore": (12.9716, 77.5946),
    "hyderabad": (17.3850, 78.4867),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "ahmedabad": (23.0225, 72.5714),
    "jaipur": (26.9124, 75.7873),
    "surat": (21.1702, 72.8311),
    "chhatrapati sambhajinagar": (19.8762, 75.3433),
    "aurangabad": (19.8762, 75.3433)
}


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate geographical distance using Haversine formula.
    Returns distance in kilometres.
    """

    earth_radius = 6371

    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    lat_difference = lat2 - lat1
    lon_difference = lon2 - lon1

    a = (
        sin(lat_difference / 2) ** 2
        + cos(lat1) * cos(lat2)
        * sin(lon_difference / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return earth_radius * c


def detect_location_change(df):

    alerts = []

    if df.empty:
        return alerts

    required_columns = {
        "transaction_id",
        "account_id",
        "timestamp",
        "location"
    }

    if not required_columns.issubset(df.columns):
        return alerts

    working_df = df.copy()

    working_df["timestamp"] = pd.to_datetime(
        working_df["timestamp"],
        errors="coerce"
    )

    working_df = working_df.dropna(
        subset=["account_id", "timestamp", "location"]
    )

    for account_id, group in working_df.groupby("account_id"):

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            current_location = str(row["location"]).strip().lower()

            if current_location not in CITY_COORDINATES:
                continue

            current_lat, current_lon = CITY_COORDINATES[
                current_location
            ]

            start_time = (
                row["timestamp"]
                - pd.Timedelta(minutes=LOCATION_WINDOW_MINUTES)
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] < row["timestamp"])
            ]

            distant_transaction_found = False

            for _, previous_row in matching.iterrows():

                previous_location = (
                    str(previous_row["location"]).strip().lower()
                )

                if previous_location not in CITY_COORDINATES:
                    continue

                previous_lat, previous_lon = CITY_COORDINATES[
                    previous_location
                ]

                distance = calculate_distance(
                    previous_lat,
                    previous_lon,
                    current_lat,
                    current_lon
                )

                if distance > LOCATION_DISTANCE_LIMIT_KM:

                    alert = create_alert(
                        row,
                        "DISTANT_LOCATION_TRANSACTION",
                        "HIGH",
                        (
                            f"Transaction location changed from "
                            f"{previous_location} to {current_location}. "
                            f"Approximate distance: {distance:.2f} km"
                        )
                    )

                    alerts.append(alert)
                    distant_transaction_found = True
                    break

            if distant_transaction_found:
                continue

    return alerts
