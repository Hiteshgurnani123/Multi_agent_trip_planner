from langchain_groq import ChatGroq

from config.setting import GROQ_API_KEY

from prompts.itinerary_prompt import ITINERARY_PROMPT

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

def itinerary_agent(state):

    print("Generating itinerary...")

    prompt = f"""
    {ITINERARY_PROMPT}

    User Query: 
    {state["user_query"]}

    Flight Details:
    {state.get("flight_details", "No flight details available")}

    Hotel Details:
    {state.get("hotel_details", "No hotel details available")}
    """

    response = llm.invoke(prompt)

    return {
        "itinerary": response.content
    }
