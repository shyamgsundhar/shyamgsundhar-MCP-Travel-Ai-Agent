from tools.location_tool import get_location
from tools.weather_tool import get_weather
def weather_agent(state):

    location = get_location(
        state["city"]
    )

    weather = get_weather(
        location["lat"],
        location["lon"]
    )

    return {
        "lat": location["lat"],
        "lon": location["lon"],
        "weather": weather
    }