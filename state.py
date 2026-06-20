from typing import TypedDict

class TravelState(TypedDict):
    city:str
    budget:str

    lat:float
    lon:float

    weather:str

    packing_list:str

    recommendation:str
    
    final_summary:str
