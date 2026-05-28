from tools.hotel_tool import search_hotels

def hotel_agent(state):

    print("Searching for hotels...")

    hotels = search_hotels(
        destination = state["destination_city"]
    )
    
    return  {
        "hotel_data": hotels
    }


    