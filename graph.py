from langgraph.graph import StateGraph

from state import TravelState

from agents.weather_agent import weather_agent
from agents.packing_agent import packing_agent
from agents.travel_advisor_agent import (
    travel_advisor_agent
)
from agents.final_report_agent import (
    final_report_agent
)

builder = StateGraph(TravelState)

builder.add_node(
    "weather",
    weather_agent
)

builder.add_node(
    "packing",
    packing_agent
)

builder.add_node(
    "advisor",
    travel_advisor_agent
)

builder.add_node(
    "final",
    final_report_agent
)

builder.set_entry_point(
    "weather"
)

builder.add_edge(
    "weather",
    "packing"
)

builder.add_edge(
    "packing",
    "advisor"
)

builder.add_edge(
    "advisor",
    "final"
)

builder.set_finish_point(
    "final"
)

graph = builder.compile()