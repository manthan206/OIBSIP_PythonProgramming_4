# OIBSIP_PythonProgramming_4
# 🌦️ Weather App – Python Project

A Python-based Weather Application that provides real-time weather information and forecasts using free weather APIs. The project includes a beginner-friendly command-line version and an advanced graphical user interface built with Tkinter.

## 📌 Project Overview

The Weather App allows users to search for weather information by city and view current weather conditions, hourly forecasts, and a five-day forecast.

The advanced version features a colourful dashboard, temperature unit conversion, and approximate location detection.

## 🎯 Objectives

- Retrieve weather information using a weather API.
- Display current weather conditions.
- Provide hourly and five-day forecasts.
- Allow users to search for different cities.
- Implement a graphical interface using Tkinter.
- Handle invalid inputs and API errors.

## ✨ Features

### Beginner Version – CLI
- City-based weather search.
- Current temperature and weather conditions.
- Humidity and wind information.
- Basic API error handling.

### Advanced Version – Tkinter GUI
- Modern, colourful weather dashboard.
- City search functionality.
- Current weather details.
- Next six hours of weather forecast.
- Five-day weather forecast.
- Celsius and Fahrenheit conversion.
- Approximate location detection using IP-based location lookup.
- Scrollable interface.
- API error handling and input validation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| Requests | API communication |
| JSON | Processing API responses |
| Open-Meteo API | Weather information and forecasts |
| Open-Meteo Geocoding API | City search and coordinates |
| IPinfo | Approximate IP-based location lookup |

## 📁 Project Structure

```text
WeatherApp/
│
├── weather_cli.py       # Beginner CLI application
├── gui.py               # Advanced Tkinter application
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project directory

```bash
cd WeatherApp
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install requests
```

### 6. Run the beginner version

```bash
python weather_cli.py
```

### 7. Run the advanced GUI version

```bash
python gui.py
```

## 🌐 APIs Used

**Open-Meteo API**

Used to retrieve current weather conditions, hourly forecasts, and daily forecasts.

Website: https://open-meteo.com/

**Open-Meteo Geocoding API**

Used to convert city names into geographical coordinates.

Website: https://open-meteo.com/en/docs/geocoding-api

**IPinfo**

Used for approximate location detection based on the user's public IP address.

Website: https://ipinfo.io/

*Note: IP-based location detection is approximate and may not identify the user's exact device location.*

## 🧪 Testing

The application can be tested using the following scenarios:

| Test Case | Expected Result |
|---|---|
| Enter a valid city | Weather information displayed |
| Enter an invalid city | Appropriate error message |
| Search different cities | Weather data updates |
| Change temperature unit | Values switch between °C and °F |
| Load hourly forecast | Next six hours displayed |
| Load daily forecast | Five-day forecast displayed |
| Check internet connection | API errors handled appropriately |
| Use My Location | Approximate location-based weather displayed |

## 🚀 Future Enhancements

- Weather maps and radar visualizations.
- Weather alerts and notifications.
- Sunrise and sunset information.
- Weather icons and animations.
- Improved location detection.
- Weather history and saved favourite cities.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Working with REST APIs.
- JSON data processing.
- Tkinter GUI development.
- Exception handling.
- Working with geographical coordinates.
- Building beginner and advanced Python applications.

## 👨‍💻 Author

**Manthan Mahakal**

BE Computer Science and Engineering – Cybersecurity

## 📜 Project Purpose

Developed as part of a Python development internship task to demonstrate practical programming skills, API integration, and graphical application development.

---

⭐ If you find this project useful, feel free to explore the repository!
