
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window

from geo_wake_controller import GeoWakeController
from alarm_sound import AlarmSound


# ---------- Theme ----------
BG = (0.055, 0.075, 0.13, 1)
PANEL = (0.10, 0.13, 0.21, 1)
ACCENT = (0.25, 0.55, 0.95, 1)
GREEN = (0.20, 0.70, 0.48, 1)
TEXT = (0.94, 0.96, 1, 1)
MUTED = (0.65, 0.72, 0.82, 1)


class GeoWakeApp(App):

    def build(self):

        Window.clearcolor = BG
        Window.minimum_width = 360
        Window.minimum_height = 600

        self.selected_distance = None
        self.alarm_active = False
        self.monitoring = False
        self.alert_triggered = False

        self.controller = GeoWakeController()
        self.alarm_sound = AlarmSound()

        self.simulated_locations = [
            (8.8990, 76.6141),
            (8.8975, 76.6141),
            (8.8955, 76.6141),
            (8.8932, 76.6141),
        ]

        self.location_index = 0

        root = BoxLayout(
            orientation="vertical",
            padding=[20, 20, 20, 20],
            spacing=15
        )

        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=4
        )

        main_layout = BoxLayout(
            orientation="vertical",
            spacing=18,
            size_hint_y=None,
            padding=[0, 5, 0, 10]
        )

        main_layout.bind(
            minimum_height=main_layout.setter("height")
        )

        # ---------- Header ----------
        header = BoxLayout(
            orientation="vertical",
            spacing=5,
            size_hint_y=None,
            height=100
        )

        title = Label(
            text="[b]GeoWake[/b]",
            markup=True,
            font_size=32,
            color=ACCENT,
            halign="left",
            valign="middle"
        )

        title.bind(size=title.setter("text_size"))

        subtitle = Label(
            text="Wake up at your destination.",
            font_size=16,
            color=MUTED,
            halign="left"
        )

        subtitle.bind(size=subtitle.setter("text_size"))

        header.add_widget(title)
        header.add_widget(subtitle)
        main_layout.add_widget(header)

        # ---------- Destination ----------
        main_layout.add_widget(
            self.make_label("YOUR DESTINATION")
        )

        self.destination_input = TextInput(
            hint_text="Enter your destination",
            multiline=False,
            size_hint_y=None,
            height=55,
            font_size=18,
            padding=[15, 15],
            foreground_color=TEXT,
            hint_text_color=MUTED,
            background_color=PANEL,
            cursor_color=ACCENT
        )

        main_layout.add_widget(self.destination_input)

        # ---------- Distance ----------
        main_layout.add_widget(
            self.make_label("ALERT DISTANCE")
        )

        distance_grid = GridLayout(
            cols=2,
            spacing=10,
            size_hint_y=None,
            height=115
        )

        distances = [
            "250 metres",
            "500 metres",
            "1 kilometre",
            "2 kilometres"
        ]

        self.distance_buttons = []

        for distance in distances:

            btn = ToggleButton(
                text=distance,
                group="distance",
                size_hint_y=None,
                height=50,
                background_normal="",
                background_color=PANEL,
                color=TEXT,
                font_size=16
            )

            btn.bind(
                on_release=lambda button, d=distance:
                self.select_distance(button, d)
            )

            self.distance_buttons.append(btn)
            distance_grid.add_widget(btn)

        main_layout.add_widget(distance_grid)

        # ---------- Action Buttons ----------
        buttons_layout = BoxLayout(
            spacing=10,
            size_hint_y=None,
            height=55
        )

        self.activate_button = Button(
            text="Activate Alarm",
            background_normal="",
            background_color=GREEN,
            color=(1, 1, 1, 1),
            font_size=17,
            bold=True
        )

        self.activate_button.bind(
            on_release=self.activate_alarm
        )

        self.cancel_button = Button(
            text="Cancel Alarm",
            background_normal="",
            background_color=(0.35, 0.38, 0.45, 1),
            color=TEXT,
            font_size=17,
            disabled=True
        )

        self.cancel_button.bind(
            on_release=self.cancel_alarm
        )

        buttons_layout.add_widget(self.activate_button)
        buttons_layout.add_widget(self.cancel_button)

        main_layout.add_widget(buttons_layout)

        # ---------- Status ----------
        main_layout.add_widget(
            self.make_label("ALARM STATUS")
        )

        self.status_label = Label(
            text="No active alarm",
            font_size=16,
            color=GREEN,
            size_hint_y=None,
            height=100,
            halign="center",
            valign="middle"
        )

        self.status_label.bind(
            size=self.status_label.setter("text_size")
        )

        main_layout.add_widget(self.status_label)

        # ---------- Map Placeholder ----------
        main_layout.add_widget(
            self.make_label("DESTINATION MAP")
        )

        map_placeholder = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=220,
            padding=15
        )

        with map_placeholder.canvas.before:

            Color(*PANEL)

            self.map_rect = RoundedRectangle(
                pos=map_placeholder.pos,
                size=map_placeholder.size,
                radius=[18]
            )

        map_placeholder.bind(
            pos=self.update_map_rect,
            size=self.update_map_rect
        )

        map_text = Label(
            text="[b]Map Preview[/b]\n\n"
                 "Your destination map\n"
                 "will appear here.\n\n"
                 "[i]Map integration coming soon[/i]",
            markup=True,
            font_size=17,
            color=MUTED,
            halign="center",
            valign="middle"
        )

        map_text.bind(
            size=map_text.setter("text_size")
        )

        map_placeholder.add_widget(map_text)
        main_layout.add_widget(map_placeholder)

        # ---------- Footer ----------
        footer = Label(
            text="GeoWake  |  Travel smarter. Sleep peacefully.",
            font_size=12,
            color=MUTED,
            size_hint_y=None,
            height=35
        )

        main_layout.add_widget(footer)

        scroll.add_widget(main_layout)
        root.add_widget(scroll)

        return root

    # ---------- Label Helper ----------
    def make_label(self, text):

        return Label(
            text=f"[b]{text}[/b]",
            markup=True,
            color=MUTED,
            font_size=14,
            size_hint_y=None,
            height=30,
            halign="left",
            valign="middle"
        )

    # ---------- Distance Selection ----------
    def select_distance(self, button, distance):

        self.selected_distance = distance

        for btn in self.distance_buttons:

            if btn.state == "down":
                btn.background_color = ACCENT
                btn.color = (1, 1, 1, 1)

            else:
                btn.background_color = PANEL
                btn.color = TEXT

    # ---------- Activate Alarm ----------
    def activate_alarm(self, instance):

        destination = self.destination_input.text.strip()

        if not destination:

            self.status_label.markup = True

            self.status_label.text = (
                "[color=ff6666]Please enter a destination.[/color]"
            )

            return

        if not self.selected_distance:

            self.status_label.markup = True

            self.status_label.text = (
                "[color=ff6666]Please select an alert distance.[/color]"
            )

            return

        radius_mapping = {
            "250 metres": 250,
            "500 metres": 500,
            "1 kilometre": 1000,
            "2 kilometres": 2000
        }

        radius = radius_mapping[self.selected_distance]

        # Simulated destination coordinates
        destination_lat = 8.8932
        destination_lon = 76.6141

        success, message = self.controller.activate_alarm(
            destination,
            destination_lat,
            destination_lon,
            radius
        )

        if not success:

            self.status_label.text = message
            return

        self.alarm_active = True
        self.monitoring = True
        self.alert_triggered = False
        self.location_index = 0

        self.status_label.markup = True

        self.status_label.text = (
            f"[color=66e0a0][b]Alarm activated![/b][/color]\n"
            f"Destination: {destination}\n"
            f"Alert radius: {self.selected_distance}\n"
            f"[i]GPS simulation starting...[/i]"
        )

        self.activate_button.disabled = True
        self.cancel_button.disabled = False
        self.destination_input.disabled = True

        for btn in self.distance_buttons:
            btn.disabled = True

        # Schedule GPS simulation without freezing the UI
        Clock.schedule_interval(
            self.simulate_gps_update,
            2
        )

    # ---------- GPS Simulation ----------
    def simulate_gps_update(self, dt):

        if not self.monitoring:
            return False

        if self.location_index >= len(self.simulated_locations):

            self.monitoring = False

            self.status_label.text = (
                "[color=ffaa66]Simulation completed.\n"
                "Destination not reached within radius.[/color]"
            )

            return False

        latitude, longitude = self.simulated_locations[
            self.location_index
        ]

        self.location_index += 1

        result = self.controller.check_location(
            latitude,
            longitude
        )

        self.status_label.markup = True

        if result.startswith("ALERT!"):

            self.monitoring = False
            self.alert_triggered = True

            self.alarm_sound.play_alarm()

            self.status_label.text = (
                "[color=ff6666][b]DESTINATION REACHED![/b][/color]\n"
                f"{result}\n\n"
                "[color=ffaa66]Alarm is ringing!\n"
                "Press Cancel Alarm to stop.[/color]"
            )

            return False

        self.status_label.text = (
            "[color=66e0a0][b]Monitoring destination...[/b][/color]\n"
            f"{result}\n"
            f"GPS update {self.location_index} "
            f"of {len(self.simulated_locations)}"
        )

        return True

    # ---------- Cancel Alarm ----------
    def cancel_alarm(self, instance):

        # Stop GPS simulation
        self.monitoring = False

        Clock.unschedule(
            self.simulate_gps_update
        )

        # Stop the sound if it is ringing
        self.alarm_sound.stop_alarm()

        # Cancel controller alarm
        self.controller.cancel_alarm()

        self.alarm_active = False
        self.alert_triggered = False
        self.selected_distance = None

        self.status_label.markup = False
        self.status_label.text = "No active alarm"

        self.activate_button.disabled = False
        self.cancel_button.disabled = True
        self.destination_input.disabled = False
        self.destination_input.text = ""

        for btn in self.distance_buttons:

            btn.disabled = False
            btn.state = "normal"
            btn.background_color = PANEL
            btn.color = TEXT

    # ---------- Map Background ----------
    def update_map_rect(self, instance, value):

        self.map_rect.pos = instance.pos
        self.map_rect.size = instance.size


if __name__ == "__main__":
    GeoWakeApp().run()
