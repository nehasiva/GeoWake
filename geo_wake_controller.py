from alarm_manager import AlarmManager
from location_engine import calculate_distance, is_within_radius


class GeoWakeController:

    def __init__(self):
        self.alarm_manager = AlarmManager()
        self.destination_lat = None
        self.destination_lon = None
        self.radius_metres = None

    def activate_alarm(self, destination_name, destination_lat,
                       destination_lon, radius_metres):

        if not isinstance(radius_metres, (int, float)):
            return False, "Radius must be numeric."

        if radius_metres < 0:
            return False, "Radius cannot be negative."

        try:
            calculate_distance(
                destination_lat,
                destination_lon,
                destination_lat,
                destination_lon
            )
        except (ValueError, TypeError):
            return False, "Invalid destination coordinates."

        success, message = self.alarm_manager.activate(
            destination_name,
            f"{radius_metres} metres"
        )

        if not success:
            return False, message

        self.destination_lat = destination_lat
        self.destination_lon = destination_lon
        self.radius_metres = radius_metres

        return True, message

    def check_location(self, current_lat, current_lon):

        if not self.alarm_manager.active:
            return "No active alarm."

        try:
            distance = calculate_distance(
                current_lat,
                current_lon,
                self.destination_lat,
                self.destination_lon
            )
        except (ValueError, TypeError):
            return "Invalid current GPS coordinates."

        if is_within_radius(
            current_lat,
            current_lon,
            self.destination_lat,
            self.destination_lon,
            self.radius_metres
        ):
            return (
                f"ALERT! You are {distance:.2f} metres "
                "from your destination. Alarm triggered!"
            )

        return (
            f"{distance:.2f} metres from destination. "
            "Alarm not triggered yet."
        )

    def cancel_alarm(self):

        message = self.alarm_manager.cancel()

        self.destination_lat = None
        self.destination_lon = None
        self.radius_metres = None

        return message


if __name__ == "__main__":

    controller = GeoWakeController()

    destination_name = "Kollam"
    destination_lat = 8.8932
    destination_lon = 76.6141
    alert_radius = 500

    success, message = controller.activate_alarm(
        destination_name,
        destination_lat,
        destination_lon,
        alert_radius
    )

    print(message)

    if success:

        # Simulated current location outside the radius
        current_lat = 8.8990
        current_lon = 76.6141

        print(
            controller.check_location(
                current_lat,
                current_lon
            )
        )

        print(controller.cancel_alarm())
