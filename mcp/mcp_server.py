from fastmcp import FastMCP

from ..tools.location_tool import get_location
from ..tools.weather_tool import get_weather

mcp = FastMCP(
    "Travel Planner MCP"
)

@mcp.tool
def location(city: str):
    return get_location(city)

@mcp.tool
def weather(lat: float, lon: float):
    return get_weather(lat, lon)

if __name__ == "__main__":
    mcp.run()