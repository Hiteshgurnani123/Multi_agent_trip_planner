from typing import TypedDict, Optional

class TravelState(TypedDict):
    user_query: str

    origin: str

    destination: str

    destination_city: str

    departure_date: str

    adults: int

    flight_data: Optional[list]

    hotel_data: Optional[list]

    itinerary: Optional[str]

    final_output: Optional[str]
