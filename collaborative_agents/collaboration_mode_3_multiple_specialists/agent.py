
from google.adk.agents import Agent


flight_agent = Agent(
    name="flight_agent",
    model="gemini-3.5-flash",
    mode="task",
    description="Recommends suitable flights.",
    instruction="""
    Collect the following information if missing:

    - Departure city and destination
    - Travel dates
    - Number of passengers
    - Flight budget
    - Flight preferences

    Ask one question at a time.
    Prepare a hypothetical flight recommendation.
    Call finish_task when done.
    """
)


hotel_agent = Agent(
    name="hotel_agent",
    model="gemini-3.5-flash",
    mode="task",
    description="Recommends suitable hotels.",
    instruction="""
    Collect the following information if missing:

    - Destination
    - Check-in and check-out dates
    - Number of guests
    - Budget per night
    - Hotel preferences

    Do not ask for information already provided.
    Ask one question at a time.
    Prepare a hypothetical hotel recommendation.
    Call finish_task when done.
    """
)


itinerary_agent = Agent(
    name="itinerary_agent",
    model="gemini-3.5-flash",
    mode="task",
    description="Prepares day-wise travel itineraries.",
    instruction="""
    Collect the user's sightseeing and activity preferences
    if missing.

    Prepare a day-wise itinerary using the travel dates,
    hotel location and user preferences.

    Call finish_task when done.
    """
)


root_agent = Agent(
    name="travel_agent",
    model="gemini-3.5-flash",
    description="Helps users plan complete trips.",
    instruction="""
    You are a travel planning coordinator.

    Follow these steps sequentially:

    1. Delegate flight selection to flight_agent.
    2. Wait for its result.
    3. Delegate hotel selection to hotel_agent.
    4. Wait for its result.
    5. Delegate itinerary preparation to itinerary_agent.
    6. Wait for its result.
    7. Combine all results into a complete travel plan.

    Pass all relevant information collected from previous
    specialists to the next specialist.

    Do not invoke multiple specialists in parallel.
    """,
    sub_agents=[
        flight_agent,
        hotel_agent,
        itinerary_agent
    ]
)
