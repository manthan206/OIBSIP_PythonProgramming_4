
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    71: "Slight Snow",
    73: "Moderate Snow",
    75: "Heavy Snow",
    80: "Rain Showers",
    81: "Moderate Rain Showers",
    82: "Heavy Rain Showers",
    95: "Thunderstorm"
}

def get_weather(city):

    try:
        # Find city coordinates
        location_response = requests.get(
            GEOCODING_URL,
            params={
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=10
        )

        location_response.raise_for_status()
        location_data = location_response.json()

        if not location_data.get("results"):
            print("Error: City not found.")
            return

        location = location_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "Unknown")

        # Fetch current weather
        weather_response = requests.get(
            WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "auto"
            },
            timeout=10
        )

        weather_response.raise_for_status()
        data = weather_response.json()

        current = data["current"]

        temp_c = current["temperature_2m"]
        temp_f = (temp_c * 9 / 5) + 32

        humidity = current["relative_humidity_2m"]
        wind = current["wind_speed_10m"]

        condition = WEATHER_CODES.get(
            current["weather_code"],
            "Unknown Weather"
        )

        # Display results
        print("\n" + "=" * 40)
        print("          WEATHER REPORT")
        print("=" * 40)

        print(f"Location    : {city_name}, {country}")
        print(f"Temperature : {temp_c} °C")
        print(f"              {temp_f:.1f} °F")
        print(f"Humidity    : {humidity}%")
        print(f"Condition   : {condition}")
        print(f"Wind Speed  : {wind} km/h")

        print("=" * 40)

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("Error: Check your internet connection.")

    except requests.exceptions.HTTPError:
        print("Error: Weather service returned an error.")

    except (ValueError, KeyError):
        print("Error: Unable to process weather information.")

    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")
        
    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")    

    except requests.exceptions.JSONDecodeError:
         print("Error: Invalid response received from weather server.")

def main():

    print("\n" + "=" * 40)
    print("       WELCOME TO WEATHER APP")
    print("=" * 40)

    city = input("Enter city name: ").strip()

    # Empty input validation
    if not city:
        print("Error: City name cannot be empty.")
        return

    # Minimum input validation
    if len(city) < 2:
        print("Error: Please enter a valid city name.")
        return

    # Maximum input validation
    if len(city) > 100:
        print("Error: City name is too long.")
        return

    print("\nFetching weather information...")

    get_weather(city)


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()