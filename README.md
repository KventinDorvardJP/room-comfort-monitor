# Study Environment Monitor IoT System

A Raspberry Pi 5 + Django IoT project for monitoring the quality of a study environment.

This system measures **temperature**, **humidity**, **brightness**, and **relative noise level**, stores the data in a database, displays it on a Django web dashboard, and sends warning notifications through the **LINE Messaging API** when the environment becomes unsuitable for studying.

> Japanese project title: **Raspberry Pi 5とDjangoを用いた学習環境モニタリングIoTシステム**

---

## Project Status

This project is planned as a school assignment for HAL Tokyo:

- **課題03:** Project proposal / planning document
- **課題04:** Actual Raspberry Pi IoT implementation

The first implementation goal is intentionally realistic: collect sensor data, save it locally, show it in Django, and send alerts. More advanced features such as AI prediction or automatic device control are treated as future improvements.

---

## Main Features

- Measure temperature and humidity
- Measure brightness / illuminance
- Measure relative noise level using an I2S MEMS microphone
- Save measurements with timestamps
- Display current values on a Django web dashboard
- Display historical data as a table and/or graph
- Check values against study-environment thresholds
- Send alerts through the LINE Messaging API
- Prevent notification spam with an alert cooldown
- Store only numeric noise-level values, not raw audio

---

## System Overview

```mermaid
flowchart LR
    A[Temperature / Humidity Sensor] --> E[Raspberry Pi 5]
    B[Brightness Sensor] --> E
    C[I2S MEMS Microphone] --> E
    E --> F[Python Data Collection Script]
    F --> G[(SQLite Database)]
    G --> H[Django Web Dashboard]
    F --> I[Threshold Checker]
    I --> J[LINE Messaging API]
    J --> K[LINE Alert Message]
```

Basic data flow:

```text
Sensors / Microphone
→ Raspberry Pi 5
→ Python data collection script
→ SQLite database
→ Django web dashboard
→ Threshold check
→ LINE notification
```

---

## Planned Hardware

| Category | Part | Purpose |
|---|---|---|
| Main board | Raspberry Pi 5 | Sensor data collection and web server |
| Temperature / humidity | BME280 or DHT22 | Measures room temperature and humidity |
| Brightness | BH1750 | Measures ambient brightness |
| Noise level | INMP441 or similar I2S MEMS microphone | Measures relative loudness / noise level |
| Local warning | LED | Shows warning status locally |
| Optional | Buzzer | Can be added later, but not required for the first build |

### Notes

- **BME280** is preferred if I2C sensors are used consistently.
- **DHT22** is also usable, but it is slower and less convenient than I2C sensors.
- **INMP441** should be used only for numeric loudness analysis. The project should not save conversations or raw audio files.

---

## Planned Software Stack

| Category | Technology | Purpose |
|---|---|---|
| Language | Python | Main development language |
| Web framework | Django | Dashboard and web interface |
| Database | SQLite | Local data storage for the first version |
| Notifications | LINE Messaging API | Sends warning messages to LINE |
| Sensor communication | I2C / GPIO / I2S | Reads sensor and microphone data |
| Frontend | HTML / CSS / JavaScript | Dashboard UI and simple graphs |

---

## Example Thresholds

These values are examples and should be adjusted after testing the real environment.

| Item | Example Warning Condition |
|---|---|
| Temperature | Above 28°C |
| Humidity | Above 70% |
| Brightness | Below a chosen minimum threshold |
| Noise level | Above a chosen relative threshold for several seconds |

Noise measurement is treated as a **relative noise level**, not a professional calibrated decibel measurement. Proper dB calibration can be added later as a future improvement.

---

## Privacy Design

This project uses a microphone only to estimate the loudness of the environment.

The system does **not** store raw audio data, voice recordings, or conversation content. Audio input is processed on the Raspberry Pi, converted into a numeric relative noise-level value, and only that numeric value is saved to the database.

This design keeps the noise-monitoring feature useful while reducing privacy risk.

---

## Planned Repository Structure

```text
study-environment-monitor/
├── README.md
├── .env.example
├── requirements.txt
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── dashboard/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── static/
├── sensor_collector/
│   ├── collector.py
│   ├── sensors/
│   │   ├── temperature_humidity.py
│   │   ├── brightness.py
│   │   └── noise_level.py
│   └── mock_data.py
├── notifications/
│   └── line_alert.py
├── docs/
│   ├── system_diagram.png
│   └── kadai03_proposal.pdf
└── scripts/
    └── run_collector.sh
```

The final structure may change during implementation, but the goal is to keep the Django app, sensor code, and notification code separated.

---

## Environment Variables

Example `.env.example`:

```env
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

LINE_CHANNEL_ACCESS_TOKEN=your-line-channel-access-token
LINE_CHANNEL_SECRET=your-line-channel-secret
LINE_TARGET_USER_ID=your-line-user-or-group-id

ALERT_COOLDOWN_MINUTES=30
TEMPERATURE_MAX=28
HUMIDITY_MAX=70
BRIGHTNESS_MIN=300
NOISE_LEVEL_MAX=0.65

SENSOR_MODE=mock
```

Use `SENSOR_MODE=mock` during development on a PC, and switch to real sensor mode on the Raspberry Pi.

---

## Installation Plan

### 1. Clone the repository

```bash
git clone https://github.com/your-username/study-environment-monitor.git
cd study-environment-monitor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the environment file

```bash
cp .env.example .env
```

Then edit `.env` and add your Django and LINE Messaging API settings.

### 5. Run database migrations

```bash
python manage.py migrate
```

### 6. Start the Django development server

```bash
python manage.py runserver 0.0.0.0:8000
```

### 7. Run the sensor collector

```bash
python sensor_collector/collector.py
```

For development without real hardware, the collector can use mock data.

---

## Planned Database Model

Example measurement fields:

| Field | Type | Description |
|---|---|---|
| `timestamp` | DateTime | Time of measurement |
| `temperature` | Float | Temperature in Celsius |
| `humidity` | Float | Humidity percentage |
| `brightness` | Float | Brightness / illuminance value |
| `noise_level` | Float | Relative noise-level value |
| `is_warning` | Boolean | Whether any threshold was exceeded |

---

## LINE Alert Flow

```mermaid
sequenceDiagram
    participant S as Sensor Collector
    participant DB as SQLite Database
    participant T as Threshold Checker
    participant L as LINE Messaging API
    participant U as User

    S->>DB: Save latest measurement
    S->>T: Check thresholds
    T-->>S: Warning detected
    S->>S: Check alert cooldown
    S->>L: Send alert message
    L->>U: Receive LINE notification
```

Example alert message:

```text
Study environment warning:
Temperature is 29.1°C, which is above the threshold of 28°C.
Please ventilate the room or adjust the air conditioner.
```

---

## Development Roadmap

| Step | Task |
|---|---|
| 1 | Confirm Raspberry Pi 5 setup |
| 2 | Test temperature / humidity sensor |
| 3 | Test brightness sensor |
| 4 | Test I2S microphone and calculate relative noise level |
| 5 | Create Django project and database model |
| 6 | Save sensor values to SQLite |
| 7 | Build dashboard current-value display |
| 8 | Add history table and simple graph |
| 9 | Add threshold checking |
| 10 | Add LINE Messaging API notifications |
| 11 | Add alert cooldown |
| 12 | Clean up README, screenshots, and diagrams |

---

## Future Improvements

These are not required for the first version, but they can make the project stronger as a portfolio project.

- Smartphone-optimized dashboard
- More detailed graphs and filtering
- User-editable threshold settings in the web UI
- AI-based prediction of bad study conditions
- Automatic fan or light control
- Cloud deployment
- PostgreSQL support
- Proper calibrated dB measurement
- Docker setup for easier deployment

---

## Important Implementation Notes

- Keep the first version simple and stable.
- Do not overcomplicate the school assignment with too many automatic-control features.
- The microphone should only calculate loudness values.
- Use the LINE Messaging API for notifications.
- Do not use LINE Notify as the main notification method.
- Add a notification cooldown to avoid sending too many alerts.
- Use mock sensor data before testing on the real Raspberry Pi.

---

## License

This project is intended for educational use. A license can be added later before publishing the repository publicly.
