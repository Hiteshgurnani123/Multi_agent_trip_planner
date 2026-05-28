from serpapi import GoogleSearch

from config.setting import SERPAPI_KEY


def search_hotels(destination):

    params = {
        "engine": "google_hotels",
        "q": f"hotels in {destination}",
        "api_key": SERPAPI_KEY,
        "check_in_date": "2026-06-15",
        "check_out_date": "2026-06-20",
        "adults": 1,
        "currency": "USD",
        "gl": "in",
        "hl": "en"
    }

    search = GoogleSearch(params)

    results = search.get_dict()
    

    hotels = []

    if "properties" in results:
        for hotel in results["properties"][:5]:
            hotels.append({
                "hotel_name": hotel.get("name"),
                "address": hotel.get("address"),
                "price": hotel.get("price", {}).get("raw"),
                "rating": hotel.get("rating"),
                "location": hotel.get("location"),
                "link": hotel.get("link")
            })

    return hotels


