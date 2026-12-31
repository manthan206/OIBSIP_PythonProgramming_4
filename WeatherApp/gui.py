
import tkinter as tk
from tkinter import ttk, messagebox
import requests
import threading
from datetime import datetime

BASE_URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"

# COLOUR THEME
BG = "#10172A"
PANEL = "#1B2540"
CARD = "#253452"
WHITE = "#FFFFFF"
MUTED = "#B8C6E0"
CYAN = "#38D9F5"
BLUE = "#477BFF"
PURPLE = "#936BFF"
PINK = "#FF70B8"
GREEN = "#45D6A0"
YELLOW = "#FFD166"
ORANGE = "#FF9F68"


class WeatherApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Weatherly | Weather Dashboard")
        self.root.geometry("1050x900")
        self.root.minsize(750, 700)
        self.root.configure(bg=BG)

        self.unit = "celsius"
        self.last_weather = None

        self.setup_ui()

    # ---------------- UI ----------------

    def setup_ui(self):

        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=28, pady=(22, 10))

        tk.Label(
            header,
            text="☀ WEATHERLY",
            font=("Segoe UI", 25, "bold"),
            bg=BG,
            fg=CYAN
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Your personal weather companion",
            font=("Segoe UI", 11),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=4)

        # Search bar
        search = tk.Frame(self.root, bg=BG)
        search.pack(fill="x", padx=28, pady=15)

        self.city_entry = tk.Entry(
            search,
            font=("Segoe UI", 13),
            bg=PANEL,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )
        self.city_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=13,
            padx=(0, 10)
        )
        self.city_entry.insert(0, "Mumbai")

        self.make_button(
            search, "🔍 Search",
            self.search_weather, BLUE
        ).pack(side="left", padx=4)

        self.make_button(
            search, "📍 My Location",
            self.my_location, PURPLE
        ).pack(side="left", padx=4)

        # Unit controls
        unit_frame = tk.Frame(self.root, bg=BG)
        unit_frame.pack(fill="x", padx=28, pady=4)

        tk.Label(
            unit_frame,
            text="Temperature:",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(side="left", padx=(0, 10))

        self.make_button(
            unit_frame, "°C",
            lambda: self.change_unit("celsius"), CYAN
        ).pack(side="left", padx=3)

        self.make_button(
            unit_frame, "°F",
            lambda: self.change_unit("fahrenheit"), PINK
        ).pack(side="left", padx=3)

        self.status = tk.Label(
            self.root,
            text="Loading weather...",
            bg=BG,
            fg=YELLOW,
            font=("Segoe UI", 10)
        )
        self.status.pack(anchor="w", padx=30, pady=8)

        # Scrollable dashboard
        outer = tk.Frame(self.root, bg=BG)
        outer.pack(fill="both", expand=True, padx=28, pady=10)

        self.canvas = tk.Canvas(
            outer,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            outer,
            orient="vertical",
            command=self.canvas.yview
        )

        self.content = tk.Frame(self.canvas, bg=BG)

        self.content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(
                self.canvas_window,
                width=e.width
            )
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.root.bind_all(
            "<MouseWheel>",
            lambda e: self.canvas.yview_scroll(
                int(-e.delta / 120), "units"
            )
        )

        self.search_weather()

    def make_button(self, parent, text, command, color):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="#10172A",
            activebackground=WHITE,
            activeforeground=BG,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9,
            bd=0
        )

    def make_section_title(self, parent, text, color=CYAN):
        tk.Label(
            parent,
            text=text,
            font=("Segoe UI", 18, "bold"),
            bg=BG,
            fg=color
        ).pack(anchor="w", pady=(15, 12))

    # ---------------- SEARCH ----------------

    def search_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "Missing City",
                "Please enter a city name."
            )
            return

        self.status.config(text=f"🌍 Finding weather for {city}...")

        threading.Thread(
            target=self.fetch_by_city,
            args=(city,),
            daemon=True
        ).start()

    def fetch_by_city(self, city):
        try:
            response = requests.get(
                GEO_URL,
                params={
                    "name": city,
                    "count": 1,
                    "language": "en",
                    "format": "json"
                },
                timeout=15
            )
            response.raise_for_status()

            results = response.json().get("results", [])

            if not results:
                self.root.after(
                    0,
                    lambda: self.status.config(
                        text="❌ City not found. Try another city."
                    )
                )
                return

            place = results[0]

            self.fetch_weather(
                place["latitude"],
                place["longitude"],
                place["name"],
                place.get("country", "")
            )

        except Exception as e:
            self.root.after(
                0,
                lambda: self.status.config(
                    text=f"Network error: {e}"
                )
            )

    # ---------------- LOCATION ----------------

    def my_location(self):
        self.status.config(
            text="📍 Detecting approximate location..."
        )

        threading.Thread(
            target=self.try_ip_location,
            daemon=True
        ).start()

    def try_ip_location(self):
        try:
            response = requests.get(
                "https://ipinfo.io/json",
                timeout=10
            )
            response.raise_for_status()

            data = response.json()
            city = data.get("city")
            region = data.get("region", "")
            country = data.get("country", "")

            if not city:
                raise ValueError("Location unavailable")

            query = ", ".join(
                x for x in [city, region, country] if x
            )

            self.fetch_by_city(query)

        except Exception:
            self.root.after(
                0,
                lambda: self.status.config(
                    text="Location unavailable. Search for a city instead."
                )
            )

    # ---------------- WEATHER API ----------------

    def fetch_weather(self, latitude, longitude, city, country):
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "is_day,"
                    "precipitation,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "hourly": (
                    "temperature_2m,"
                    "precipitation_probability,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "daily": (
                    "weather_code,"
                    "temperature_2m_max,"
                    "temperature_2m_min,"
                    "precipitation_probability_max"
                ),
                "temperature_unit": self.unit,
                "wind_speed_unit": "kmh",
                "timezone": "auto",
                "forecast_days": 5
            }

            response = requests.get(
                BASE_URL,
                params=params,
                timeout=20
            )
            response.raise_for_status()

            data = response.json()

            self.last_weather = {
                "data": data,
                "city": city,
                "country": country
            }

            self.root.after(
                0,
                lambda: self.display_weather(
                    data, city, country
                )
            )

        except Exception as e:
            self.root.after(
                0,
                lambda: self.status.config(
                    text=f"Unable to load weather: {e}"
                )
            )

    # ---------------- WEATHER DETAILS ----------------

    def weather_description(self, code):
        descriptions = {
            0: "Clear Sky",
            1: "Mainly Clear",
            2: "Partly Cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Rime Fog",
            51: "Light Drizzle",
            53: "Drizzle",
            55: "Heavy Drizzle",
            61: "Light Rain",
            63: "Moderate Rain",
            65: "Heavy Rain",
            71: "Light Snow",
            73: "Snow",
            75: "Heavy Snow",
            80: "Rain Showers",
            81: "Showers",
            82: "Heavy Showers",
            95: "Thunderstorm",
            96: "Thunderstorm with Hail",
            99: "Heavy Thunderstorm"
        }
        return descriptions.get(code, "Weather Unavailable")

    def weather_emoji(self, code):
        if code == 0:
            return "☀️"
        if code in (1, 2):
            return "🌤️"
        if code == 3:
            return "☁️"
        if code in (45, 48):
            return "🌫️"
        if code in (51, 53, 55, 61, 63, 65, 80, 81, 82):
            return "🌧️"
        if code in (71, 73, 75):
            return "❄️"
        if code >= 95:
            return "⛈️"
        return "🌡️"

    # ---------------- CURRENT WEATHER ----------------

    def display_weather(self, data, city, country):
        for widget in self.content.winfo_children():
            widget.destroy()

        current = data["current"]
        code = current.get("weather_code", -1)

        self.status.config(
            text=f"✓ Weather updated for {city}, {country}"
        )

        # Main colourful weather panel
        hero = tk.Frame(
            self.content,
            bg="#344B91",
            padx=25,
            pady=22,
            highlightbackground=CYAN,
            highlightthickness=1
        )
        hero.pack(fill="x", pady=12)

        tk.Label(
            hero,
            text=f"📍 {city}, {country}",
            font=("Segoe UI", 18, "bold"),
            bg="#344B91",
            fg=WHITE
        ).pack(anchor="w")

        tk.Label(
            hero,
            text=self.weather_emoji(code),
            font=("Segoe UI", 42),
            bg="#344B91",
            fg=YELLOW
        ).pack(pady=(8, 0))

        tk.Label(
            hero,
            text=f"{current['temperature_2m']}°",
            font=("Segoe UI", 48, "bold"),
            bg="#344B91",
            fg=WHITE
        ).pack()

        tk.Label(
            hero,
            text=self.weather_description(code),
            font=("Segoe UI", 15, "bold"),
            bg="#344B91",
            fg=CYAN
        ).pack(pady=3)

        # Detail cards
        details = tk.Frame(self.content, bg=BG)
        details.pack(fill="x", pady=10)

        items = [
            ("🌡️", "FEELS LIKE",
             f"{current['apparent_temperature']}°", ORANGE),
            ("💧", "HUMIDITY",
             f"{current['relative_humidity_2m']}%", CYAN),
            ("💨", "WIND SPEED",
             f"{current['wind_speed_10m']} km/h", GREEN),
            ("🌧️", "RAINFALL",
             f"{current.get('precipitation', 0)} mm", PURPLE)
        ]

        for emoji, title, value, color in items:
            card = tk.Frame(
                details,
                bg=CARD,
                padx=10,
                pady=15
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=4
            )

            tk.Label(
                card,
                text=emoji,
                font=("Segoe UI", 21),
                bg=CARD,
                fg=color
            ).pack()

            tk.Label(
                card,
                text=title,
                font=("Segoe UI", 8, "bold"),
                bg=CARD,
                fg=MUTED
            ).pack(pady=4)

            tk.Label(
                card,
                text=value,
                font=("Segoe UI", 12, "bold"),
                bg=CARD,
                fg=color
            ).pack()

        self.display_hourly_forecast(data)
        self.display_daily_forecast(data)

    # ---------------- HOURLY FORECAST ----------------

    def display_hourly_forecast(self, data):
        self.make_section_title(
            self.content, "⏰  NEXT 6 HOURS", CYAN
        )

        hourly = data.get("hourly", {})

        times = hourly.get("time", [])
        temps = hourly.get("temperature_2m", [])
        codes = hourly.get("weather_code", [])
        rain = hourly.get("precipitation_probability", [])
        winds = hourly.get("wind_speed_10m", [])

        if not times or not temps:
            tk.Label(
                self.content,
                text="Hourly forecast unavailable.",
                bg=BG,
                fg=MUTED
            ).pack(anchor="w")
            return

        now = datetime.fromisoformat(data["current"]["time"])
        upcoming = []

        for i, time_value in enumerate(times):
            forecast_time = datetime.fromisoformat(time_value)
            if forecast_time >= now:
                upcoming.append(i)
            if len(upcoming) == 6:
                break

        if not upcoming:
            return

        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x")

        colours = [BLUE, PURPLE, "#147F9C", "#9B5DE5", "#D45D9E", "#247C86"]

        for position, i in enumerate(upcoming):
            card = tk.Frame(
                row,
                bg=colours[position % len(colours)],
                padx=8,
                pady=15
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=3
            )

            time_text = datetime.fromisoformat(
                times[i]
            ).strftime("%I %p")

            code = codes[i] if i < len(codes) else -1
            rain_value = rain[i] if i < len(rain) else "N/A"
            wind_value = winds[i] if i < len(winds) else "N/A"

            tk.Label(
                card,
                text=time_text,
                bg=colours[position % len(colours)],
                fg=WHITE,
                font=("Segoe UI", 9, "bold")
            ).pack()

            tk.Label(
                card,
                text=self.weather_emoji(code),
                bg=colours[position % len(colours)],
                fg=WHITE,
                font=("Segoe UI", 21)
            ).pack(pady=5)

            tk.Label(
                card,
                text=f"{temps[i]}°",
                bg=colours[position % len(colours)],
                fg=WHITE,
                font=("Segoe UI", 16, "bold")
            ).pack()

            tk.Label(
                card,
                text=f"Rain {rain_value}%",
                bg=colours[position % len(colours)],
                fg=WHITE,
                font=("Segoe UI", 8)
            ).pack(pady=3)

            tk.Label(
                card,
                text=f"Wind {wind_value}",
                bg=colours[position % len(colours)],
                fg=WHITE,
                font=("Segoe UI", 8)
            ).pack()

    # ---------------- DAILY FORECAST ----------------

    def display_daily_forecast(self, data):
        self.make_section_title(
            self.content, "📅  5-DAY FORECAST", PINK
        )

        daily = data.get("daily", {})

        dates = daily.get("time", [])
        codes = daily.get("weather_code", [])
        maximum = daily.get("temperature_2m_max", [])
        minimum = daily.get("temperature_2m_min", [])
        rain = daily.get("precipitation_probability_max", [])

        if not dates or not maximum or not minimum:
            tk.Label(
                self.content,
                text="Daily forecast unavailable.",
                bg=BG,
                fg=MUTED
            ).pack(anchor="w")
            return

        colours = [BLUE, PURPLE, "#147F9C", "#9B5DE5", "#D45D9E"]

        for i, date_value in enumerate(dates[:5]):
            color = colours[i % len(colours)]
            code = codes[i] if i < len(codes) else -1
            rain_value = rain[i] if i < len(rain) else "N/A"

            card = tk.Frame(
                self.content,
                bg=CARD,
                padx=15,
                pady=13
            )
            card.pack(fill="x", pady=5)

            date_text = datetime.fromisoformat(
                date_value
            ).strftime("%A, %d %b")

            tk.Label(
                card,
                text=date_text,
                bg=CARD,
                fg=WHITE,
                font=("Segoe UI", 11, "bold"),
                width=17,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                card,
                text=self.weather_emoji(code),
                bg=CARD,
                fg=YELLOW,
                font=("Segoe UI", 21)
            ).pack(side="left", padx=8)

            tk.Label(
                card,
                text=self.weather_description(code),
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 9),
                width=17,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                card,
                text=f"💧 {rain_value}%",
                bg=CARD,
                fg=CYAN,
                font=("Segoe UI", 10, "bold")
            ).pack(side="right", padx=8)

            tk.Label(
                card,
                text=f"{minimum[i]}° / {maximum[i]}°",
                bg=CARD,
                fg=color,
                font=("Segoe UI", 11, "bold")
            ).pack(side="right", padx=8)

        tk.Label(
            self.content,
            text="Powered by Open-Meteo",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(pady=20)

    # ---------------- UNIT SWITCH ----------------

    def change_unit(self, unit):
        if self.unit == unit:
            return

        self.unit = unit

        if not self.last_weather:
            return

        data = self.last_weather["data"]

        self.status.config(text="Updating temperature units...")

        threading.Thread(
            target=self.fetch_weather,
            args=(
                data["latitude"],
                data["longitude"],
                self.last_weather["city"],
                self.last_weather["country"]
            ),
            daemon=True
        ).start()


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
