
import winsound
import threading


class AlarmSound:

    def __init__(self):
        self.is_playing = False
        self.stop_event = threading.Event()
        self.sound_thread = None

    def play_alarm(self):

        if self.is_playing:
            print("Alarm is already playing.")
            return

        self.stop_event.clear()
        self.is_playing = True

        self.sound_thread = threading.Thread(
            target=self._sound_loop,
            daemon=True
        )

        self.sound_thread.start()

        print("Alarm started.")

    def _sound_loop(self):

        try:
            while not self.stop_event.is_set():

                winsound.Beep(1000, 700)

                # Pause between beeps, but remain stoppable
                if self.stop_event.wait(0.3):
                    break

        finally:
            self.is_playing = False
            print("Alarm sound stopped.")

    def stop_alarm(self):

        if not self.is_playing:
            print("No alarm is currently playing.")
            return

        self.stop_event.set()

        if self.sound_thread is not None:
            self.sound_thread.join()

        self.is_playing = False

        print("Alarm manually stopped.")


if __name__ == "__main__":

    alarm = AlarmSound()

    print("Continuous alarm test.")

    alarm.play_alarm()

    try:
        input("Press ENTER to stop the alarm...\n")

    finally:
        alarm.stop_alarm()

    print("Alarm test completed.")
