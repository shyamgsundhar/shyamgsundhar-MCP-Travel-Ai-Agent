from requests import request
import requests

def get_location(city:str):
    url = (
        f"https://nominatim.openstreetmap.org/search"
        f"?q={city}&format=json&limit=1"
    )

    response=requests.get(
        url,
        headers={
            "User-Agent":"travel-planner"
        }
    )

    data=response.json()[0]

    return{
        "lat":data['lat'],
        "lon":data['lon'],
    }

    