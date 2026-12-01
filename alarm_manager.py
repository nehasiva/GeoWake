class AlarmManager:
    """Manages GeoWake alarm state and validation."""

    def __init__(self):
        self.active = False
        self.destination = None
        self.distance = None

    def activate(self, destination, distance):
        destination = destination.strip()

        if not destination:
            return False, "Destination cannot be empty."

        if not distance:
            return False, "Alert distance must be selected."

        if self.active:
            return False, "An alarm is already active."

        self.destination = destination
        self.distance = distance
        self.active = True

        return True, "Alarm activated successfully."

    def cancel(self):
        self.active = False
        self.destination = None
        self.distance = None

        return "Alarm cancelled."

    def get_status(self):
        if not self.active:
            return "No active alarm"

        return (
            f"Destination: {self.destination} | "
            f"Distance: {self.distance}"
        )