from langgraph.graph import StateGraph , START, END
from state.travel_state import TravelState
from agents.flight_agent import flight_agent
from agents.hotel_agent import hotel_agent
from agents.itinerary_agent import itinerary_agent
from agents.final_agent import final_agent
from memory.postgres_checkpointer import checkpointer


builder = StateGraph(TravelState)

builder.add_node("flight_agent", flight_agent)
builder.add_node("hotel_agent", hotel_agent)
builder.add_node("itinerary_agent", itinerary_agent)
builder.add_node("final_agent", final_agent)


builder.add_edge(START, "flight_agent")
builder.add_edge(START, "hotel_agent")

builder.add_edge("flight_agent", "itinerary_agent")
builder.add_edge("hotel_agent", "itinerary_agent")
builder.add_edge("itinerary_agent", "final_agent")
builder.add_edge("final_agent", END)

graph = builder.compile(
    checkpointer=checkpointer
)