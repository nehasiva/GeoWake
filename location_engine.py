import math


EARTH_RADIUS_METRES = 6371000


def validate_coordinates(latitude, longitude):
    if not isinstance(latitude, (int, float)) or not isinstance(longitude, (int, float)):
        raise ValueError("Coordinates must be numeric.")

    if not math.isfinite(latitude) or not math.isfinite(longitude):
        raise ValueError("Coordinates must be finite numbers.")

    if not -90 <= latitude <= 90:
        raise ValueError("Latitude must be between -90 and 90.")

    if not -180 <= longitude <= 180:
        raise ValueError("Longitude must be between -180 and 180.")

    return True


def calculate_distance(lat1, lon1, lat2, lon2):
    validate_coordinates(lat1, lon1)
    validate_coordinates(lat2, lon2)

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = EARTH_RADIUS_METRES * c

    return distance


def is_within_radius(current_lat, current_lon, destination_lat,
                      destination_lon, radius_metres):

    if not isinstance(radius_metres, (int, float)):
        raise ValueError("Radius must be numeric.")

    if not math.isfinite(radius_metres) or radius_metres < 0:
        raise ValueError("Radius must be a non-negative finite number.")

    distance = calculate_distance(
        current_lat,
        current_lon,
        destination_lat,
        destination_lon
    )

    return distance <= radius_metres


if __name__ == "__main__":

    # Simulated current location
    current_lat = 8.8932
    current_lon = 76.6141

    # Simulated destination location
    destination_lat = 8.8990
    destination_lon = 76.6141

    alert_radius = 500

    distance = calculate_distance(
        current_lat,
        current_lon,
        destination_lat,
        destination_lon
    )

    print(f"Distance to destination: {distance:.2f} metres")

    if is_within_radius(
        current_lat,
        current_lon,
        destination_lat,
        destination_lon,
        alert_radius
    ):
        print("You are within the alert radius!")
    else:
        print("You are outside the alert radius.")