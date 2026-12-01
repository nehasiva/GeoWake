# GeoWake – GPS-Based Destination Alarm

**Wake up at your destination, not after you've passed it!**

GeoWake is a Python-based destination alarm application designed to help bus and train travellers avoid missing their destinations. Users can enter a destination, select an alert radius, and receive an alarm when they approach their selected location.

## Project Overview

Travellers often fall asleep or become distracted during journeys and accidentally miss their stops. GeoWake aims to address this problem through destination-based location monitoring and an automatic alarm system.

The application combines location search, distance calculation, alarm management, and a graphical user interface.

## Key Features

- **Destination Search:** Search for a destination and retrieve its geographical coordinates.
- **Custom Alert Radius:** Select an alert distance of 250 metres, 500 metres, 1 kilometre, or 2 kilometres.
- **Distance Calculation:** Calculate the distance between the current location and the destination.
- **Alarm Management:** Activate and cancel destination alarms.
- **Continuous Alarm:** Generate a continuous audible alert when the destination alert condition is reached.
- **Graphical User Interface:** Interact with the application through a Kivy-based interface.

## Technologies Used

- Python 3.12
- Kivy
- GeoPy
- OpenStreetMap Nominatim
- Plyer
- Threading
- Geographical distance calculations

## Project Structure

```text
GeoWake/
│
├── alarm_manager.py
├── alarm_sound.py
├── destination_search.py
├── geo_wake_controller.py
├── gps_manager.py
├── gps_monitor.py
├── location_engine.py
└── main.py
```

## How It Works

1. The user enters a destination.
2. The application searches for the destination and retrieves its coordinates.
3. The user selects an alert radius.
4. The location-monitoring component checks the distance from the destination.
5. When the alert condition is reached, the alarm is triggered.
6. The user can manually cancel the alarm.

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/nehasiva/GeoWake.git
```

**2. Navigate to the project directory**

```bash
cd GeoWake
```

**3. Install the required packages**

```bash
pip install kivy geopy plyer
```

**4. Run the application**

```bash
python main.py
```

## Current Development Status

GeoWake currently has a working Kivy interface, destination-search functionality, distance calculation, alarm management, and simulated location monitoring.

Real-device GPS integration, reliable background location tracking, Android permissions, and Android APK packaging are areas for further development.

## Future Enhancements

- Real-time GPS tracking.
- Background location monitoring.
- Interactive map integration.
- Android application support.
- Improved destination search and location selection.
- Battery-efficient location monitoring.

## Project Goal

The goal of GeoWake is to make travelling more convenient by helping passengers reach their destinations without worrying about missing their stops.

---

**Developed by:** Neha Siva

**Project:** GeoWake – GPS-Based Destination Alarm Application
