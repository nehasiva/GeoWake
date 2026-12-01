
from kivy.utils import platform
from plyer import gps


class GPSManager:

    def __init__(self):

        self.is_running = False
        self.last_location = None

        self.on_location_callback = None
        self.on_status_callback = None

    def start_gps(self, on_location=None, on_status=None):

        if self.is_running:
            return False, "GPS is already running."

        # This version is intended for Android devices.
        if platform != "android":
            return (
                False,
                "Live GPS is available only when GeoWake "
                "runs on a supported mobile device."
            )

        self.on_location_callback = on_location
        self.on_status_callback = on_status

        try:

            gps.configure(
                on_location=self._on_location,
                on_status=self._on_status
            )

            gps.start(
                minTime=1000,
                minDistance=1
            )

            self.is_running = True

            return True, "GPS started successfully."

        except Exception as error:

            self.is_running = False

            return False, f"Unable to start GPS: {error}"

    def _on_location(self, **kwargs):

        try:

            latitude = float(kwargs["lat"])
            longitude = float(kwargs["lon"])

            self.last_location = {
                "latitude": latitude,
                "longitude": longitude
            }

            if self.on_location_callback:

                self.on_location_callback(
                    latitude,
                    longitude
                )

        except (KeyError, TypeError, ValueError):

            if self.on_status_callback:
                self.on_status_callback(
                    "Received invalid GPS coordinates."
                )

    def _on_status(self, stype, status):

        if self.on_status_callback:

            self.on_status_callback(
                f"{stype}: {status}"
            )

    def stop_gps(self):

        if not self.is_running:
            return "GPS is not running."

        try:

            gps.stop()

            self.is_running = False

            return "GPS stopped successfully."

        except Exception as error:

            return f"Unable to stop GPS: {error}"


if __name__ == "__main__":

    manager = GPSManager()

    def location_received(latitude, longitude):

        print("GPS Location Received")
        print("Latitude:", latitude)
        print("Longitude:", longitude)

    def status_received(message):

        print("GPS Status:", message)

    success, message = manager.start_gps(
        on_location=location_received,
        on_status=status_received
    )

    print(message)
