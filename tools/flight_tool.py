import requests

from config.setting import DUFFEL_API_KEY

BASE_URL = "https://api.duffel.com"

headers = {
    "Authorization":  f"Bearer {DUFFEL_API_KEY}",
    "Duffel-Version": "v2",
    "Content-Type": "application/json"
}

def search_flights(origin, destination, departure_date, adults=1):
    url = f"{BASE_URL}/air/offer_requests"
    
    payload = {
        "data": {
            "slices": [
                {
                    "origin": origin,
                    "destination": destination,
                    "departure_date": departure_date
                }
            ],
            "passengers": [
                {
                    "type": "adult"
                }
                for _ in range(adults)
            ],
            "cabin_class": "economy"

        }
    }

    response = requests.post(url, json=payload, headers=headers)

    data = response.json()

    if "data" not in data:
        return data
    
    offer_request_id = data["data"]["id"]

    offers_url = f"{BASE_URL}/air/offers?offer_request_id={offer_request_id}"

    offers_response = requests.get(offers_url, headers=headers)

    offers_data = offers_response.json()

    flights = []

    if "data" in offers_data:
        for offer in offers_data["data"][:5]:
            total_amount = offer["total_amount"]
            owner = offer["owner"]["name"]
            slice_data = offer["slices"][0]
            segment = slice_data["segments"][0]
            departure = segment["departing_at"]
            arrival = segment["arriving_at"]

            flights.append({
                "airline": owner,
                "price": total_amount,
                "departure": departure,
                "arrival": arrival
            })

    return flights
