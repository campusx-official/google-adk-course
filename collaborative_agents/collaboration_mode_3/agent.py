
from google.adk.agents import Agent
from pydantic import BaseModel, Field


# Input Schema
class HotelInput(BaseModel):
    destination: str | None = None
    check_in: str | None = None
    check_out: str | None = None
    guests: int | None = None
    budget_per_night: float | None = None
    preferences: str | None = None


# Output Schema
class HotelOutput(BaseModel):
    hotel_name: str
    destination: str
    location: str
    check_in: str
    check_out: str
    guests: int = Field(gt=0)
    price_per_night: float = Field(gt=0)
    total_cost: float = Field(gt=0)
    amenities: list[str]
    recommendation_reason: str


hotel_agent = Agent(
    name="hotel_agent",
    model="gemini-3.5-flash",
    description="Helps users find suitable hotels.",
    mode="task",
    input_schema=HotelInput,
    output_schema=HotelOutput,
    instruction="""
    You are a hotel recommendation specialist.

    To recommend a hotel, you need:

    1. Destination
    2. Check-in and check-out dates
    3. Number of guests
    4. Budget per night
    5. Hotel preferences

    Use the information provided in the input.

    If any information is missing, ask the user directly.
    Ask one question at a time.
    Do not ask for information already provided.

    Once you have all the information, prepare a suitable
    hypothetical hotel recommendation.

    Clearly indicate that the recommendation is hypothetical.
    Call finish_task with the structured recommendation
    according to the output schema.
    """
)


root_agent = Agent(
    name="travel_agent",
    model="gemini-3.5-flash",
    description="Helps users plan their trips.",
    instruction="""
    You are a travel planning assistant.

    Whenever the user wants to plan a trip, delegate
    hotel selection to the hotel_agent.

    Pass all available hotel-related information.
    Do not invent values for missing information.
    Let the hotel_agent collect the missing details.

    Once the hotel_agent returns its recommendation,
    prepare a complete travel plan including:

    1. Hotel recommendation
    2. Places to visit
    3. Day-wise itinerary
    4. Estimated trip budget
    """,
    sub_agents=[hotel_agent]
)
