# from langchain_groq import ChatGroq
# from config.setting import GROQ_API_KEY

# llm = ChatGroq(
#     api_key=GROQ_API_KEY,
#     model_name="llama-3.3-70b-versatile"
# )

# response = llm.invoke("What is the capital of France?")

# print(response.content)


# from tools.flight_tool import search_flights

# flights = search_flights(
#     origin="DEL",
#     destination="NRT",
#     departure_date="2026-06-15",
# )

# print(flights)

# from agents.flight_agent import flight_agent

# state = {
#     "user_query": "I want to fly from Delhi to Tokyo",
#     "origin": "DEL",
#     "destination": "NRT",
#     "departure_date": "2026-06-15",
#     "adults": 1
# }

# result = flight_agent(state)
# print(result)

# from agents.hotel_agent import hotel_agent

# state = {
#     "destination_city": "Tokyo"
# }

# result = hotel_agent(state)
# print(result)

from graph.builder import graph

initial_state = {
    # "user_query": """I want to fly from Delhi to Tokyo and find hotels in Tokyo.
    # Also create a complete 5-day itinerary""",
    "origin": "DEL",
    "destination": "NRT",
    "destination_city": "Tokyo",
    "departure_date": "2026-06-15",
    "adults": 1,
    
}

config = {
    "configurable": {
        "thread_id": "tokyo_trip",
        "user_id": "user_123"
    }
}

print("AI Travel Planner Started")
print("Type 'exit' to stop the planner")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Exiting AI Travel Planner. Goodbye!")
        break

    initial_state["user_query"] = user_input

    query = user_input.lower()

    if "flight" in query or "flights" in query:
        from agents.flight_agent import flight_agent
        result = flight_agent(initial_state)
        initial_state.update(result)
        print(result["flight_data"])

    elif "hotel" in query or "hotels" in query:
        from agents.hotel_agent import hotel_agent
        result = hotel_agent(initial_state)
        initial_state.update(result)
        print(result["hotel_data"])

    elif "itinerary" in query:
        from agents.itinerary_agent import itinerary_agent
        result = itinerary_agent(initial_state)
        initial_state.update(result)
        print(result["itinerary"])

    else:
        result = {
            "Final_output": f"Your destination is {initial_state['destination_city']}. Your departure date is {initial_state['departure_date']}."
        }
        print(result["Final_output"])
    # result = graph.invoke(initial_state, config=config)

    # print("Final Result:")
    # print(result["final_output"])

    print("\n" + "="*50 + "\n")