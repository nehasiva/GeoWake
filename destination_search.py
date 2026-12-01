
from geopy.geocoders import Nominatim
from geopy.exc import (
    GeocoderTimedOut,
    GeocoderUnavailable,
    GeocoderServiceError
)


class DestinationSearch:

    def __init__(self):

        self.geolocator = Nominatim(
            user_agent="GeoWake_Destination_Alarm_App"
        )

    def search_destination(self, place_name):

        place_name = place_name.strip()

        if not place_name:
            return None, "Please enter a destination."

        try:

            location = self.geolocator.geocode(
                place_name,
                exactly_one=True,
                timeout=10
            )

            if location is None:
                return None, "Destination not found."

            destination = {
                "name": location.address,
                "latitude": location.latitude,
                "longitude": location.longitude
            }

            return destination, "Destination found successfully."

        except GeocoderTimedOut:
            return None, "Location search timed out. Please try again."

        except GeocoderUnavailable:
            return None, "Location service is unavailable. Check your internet."

        except GeocoderServiceError:
            return None, "Unable to retrieve destination details."

        except Exception as error:
            return None, f"Unexpected error: {error}"


if __name__ == "__main__":

    search = DestinationSearch()

    place = input("Enter destination: ")

    result, message = search.search_destination(place)

    print(message)

    if result:

        print("\nDestination Details")
        print("--------------------")
        print("Name:", result["name"])
        print("Latitude:", result["latitude"])
        print("Longitude:", result["longitude"])
