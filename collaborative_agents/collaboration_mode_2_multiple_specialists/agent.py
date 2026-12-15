from google.adk.agents import Agent

MODEL = "gemini-3.5-flash"


# --------------------------------------------------
# 1. Transport Agent
# --------------------------------------------------

transport_agent = Agent(
    name="transport_agent",
    model=MODEL,
    description="""
    Recommends transportation options between
    the source and destination cities.
    """,
    instruction="""
    You are a transportation specialist.

    Recommend suitable transportation options
    based on the user's budget and preferences.

    Include estimated cost and travel duration.

    Return your findings to the calling agent.
    """,
    mode="single_turn"
)


# --------------------------------------------------
# 2. Hotel Agent
# --------------------------------------------------

hotel_agent = Agent(
    name="hotel_agent",
    model=MODEL,
    description="""
    Recommends accommodation based on destination,
    budget and number of travellers.
    """,
    instruction="""
    You are an accommodation specialist.

    Recommend suitable areas and hotel categories.

    Include estimated nightly rates and total
    accommodation cost.

    Return your findings to the calling agent.
    """,
    mode="single_turn"
)


# --------------------------------------------------
# 3. Activity Agent
# --------------------------------------------------

activity_agent = Agent(
    name="activity_agent",
    model=MODEL,
    description="""
    Recommends tourist attractions, local experiences
    and food options at a destination.
    """,
    instruction="""
    You are a sightseeing and activities specialist.

    Recommend suitable attractions, activities
    and food experiences.

    Include estimated cost and time required
    for each activity.

    Return your findings to the calling agent.
    """,
    mode="single_turn"
)


# --------------------------------------------------
# 4. Travel Planner Agent
# --------------------------------------------------

root_agent = Agent(
    name="travel_planner",
    model=MODEL,
    description="Creates personalized travel itineraries.",

    instruction="""
    You are an expert travel planner.

    Understand the user's destination, budget,
    trip duration and preferences.

    For complete travel plans:

    1. Consult transport_agent for transportation.
    2. Consult hotel_agent for accommodation.
    3. Consult activity_agent for sightseeing.

    After receiving their recommendations:

    4. Calculate the estimated total trip cost.
    5. Resolve scheduling and budget conflicts.
    6. Adjust recommendations wherever necessary.
    7. Create a complete day-wise itinerary.

    For specific queries, consult only the
    relevant specialist.

    Always generate the final response yourself.

    Clearly mention that prices are estimates,
    not live booking prices.
    """,

    sub_agents=[
        transport_agent,
        hotel_agent,
        activity_agent
    ]
)