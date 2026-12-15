from google.adk.agents import Agent
from pydantic import BaseModel

MODEL = "gemini-3.5-flash"


# --------------------------------------------------
# 1. Input Schema
# --------------------------------------------------

class HotelInput(BaseModel):
    city: str
    number_of_guests: int
    budget_per_night: int


# --------------------------------------------------
# 2. Output Schema
# --------------------------------------------------

class HotelOutput(BaseModel):
    recommended_area: str
    hotel_type: str
    estimated_price: int


# --------------------------------------------------
# 3. Hotel Recommendation Agent
# --------------------------------------------------

hotel_agent = Agent(
    name="hotel_agent",
    model=MODEL,
    description="Recommends suitable accommodation.",

    instruction="""
    Recommend a suitable area and hotel category
    based on the city, number of guests and budget.

    Return an estimated price in INR.
    Do not claim to have checked live hotel prices.
    """,

    mode="single_turn",
    input_schema=HotelInput,
    output_schema=HotelOutput,
    include_contents="default"
)


# --------------------------------------------------
# 4. Travel Planner Agent
# --------------------------------------------------

root_agent = Agent(
    name="travel_planner",
    model=MODEL,

    instruction="""
    You are a travel planner.

    Use hotel_agent to get accommodation recommendations.

    Based on its recommendations, create a complete
    travel itinerary including sightseeing, food,
    transportation and accommodation.
    """,

    sub_agents=[hotel_agent]
)