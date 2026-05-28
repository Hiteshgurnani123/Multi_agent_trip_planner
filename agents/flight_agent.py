from tools.flight_tool import search_flights

def flight_agent(state):

    print("Searching for flights...")

    flights = search_flights(
        origin=state["origin"],
        destination=state["destination"],
        departure_date=state["departure_date"],
        adults=state["adults"]
    )

    return {
        "flight_data": flights
    }