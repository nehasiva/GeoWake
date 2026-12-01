from geo_wake_controller import GeoWakeController
from alarm_sound import AlarmSound


class GPSMonitor:

    def __init__(self, controller):
        self.controller = controller
        self.alarm_sound = AlarmSound()
        self.monitoring = False
        self.alert_triggered = False

    def start_monitoring(self, simulated_locations):

        if not self.controller.alarm_manager.active:
            print("No active destination alarm.")
            return

        self.monitoring = True
        self.alert_triggered = False

        print("\nGPS monitoring started.\n")

        for latitude, longitude in simulated_locations:

            if not self.monitoring:
                break

            result = self.controller.check_location(
                latitude,
                longitude
            )

            print(f"GPS Update: {latitude}, {longitude}")
            print(result)
            print("-" * 40)

            if result.startswith("ALERT!"):

                print("Destination alert detected!")

                self.alert_triggered = True
                self.alarm_sound.play_alarm()

                self.stop_monitoring()
                break

        if self.monitoring:
            print("Simulation completed.")
            self.stop_monitoring()

    def stop_monitoring(self):

        self.monitoring = False
        print("GPS monitoring stopped.")

    def stop_alarm(self):

        self.alarm_sound.stop_alarm()


if __name__ == "__main__":

    controller = GeoWakeController()
    monitor = GPSMonitor(controller)

    destination_lat = 8.8932
    destination_lon = 76.6141
    radius = 500

    success, message = controller.activate_alarm(
        "Kollam",
        destination_lat,
        destination_lon,
        radius
    )

    print(message)

    if success:

        simulated_locations = [
            (8.8990, 76.6141),
            (8.8975, 76.6141),
            (8.8955, 76.6141),
            (8.8932, 76.6141),
        ]

        monitor.start_monitoring(simulated_locations)

        if monitor.alert_triggered:

            try:
                input(
                    "\nAlarm is ringing! "
                    "Press ENTER to stop it...\n"
                )

            finally:
                monitor.stop_alarm()

    controller.cancel_alarm()
    print("Destination alarm cancelled.")