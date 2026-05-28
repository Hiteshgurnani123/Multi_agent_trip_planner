from langchain_groq import ChatGroq
from config.setting import GROQ_API_KEY

from prompts import final_prompt
from prompts.final_prompt import FINAL_PROMPT

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

def final_agent(state):

    print("Invoking Final Agent...")

    prompt = f"""
    {FINAL_PROMPT}

    FIIGHT DATA:
    {state.get("flight_data")}

    HOTEL DATA:
    {state.get("hotel_data")}

    ITINERARY:
    {state.get("itinerary")}

    """

    response = llm.invoke(prompt)

    return {
        "final_output": response.content
    }