from google.adk.agents import Agent
from google.adk.tools import ToolContext
from google.adk.agents.callback_context import CallbackContext

MODEL = "gemini-3.5-flash"


# --------------------------------------------------
# Callback - Inspect session and state
# --------------------------------------------------

def inspect_context(callback_context: CallbackContext):

    print("\n" + "=" * 50)

    print("Agent:", callback_context.agent_name)

    print("Session ID:", callback_context.session.id)

    print("Invocation ID:", callback_context.invocation_id)

    print("State:", callback_context.state.to_dict())

    print("=" * 50 + "\n")

    return None


# --------------------------------------------------
# Tool 1 - Write to session state
# --------------------------------------------------

def save_course_preference(
    course_name: str,
    tool_context: ToolContext
) -> dict:
    """Save the student's preferred course in session state."""

    tool_context.state["preferred_course"] = course_name

    return {
        "status": "success",
        "preferred_course": course_name
    }


# --------------------------------------------------
# Tool 2 - Read from session state
# --------------------------------------------------

def get_course_preference(
    tool_context: ToolContext
) -> dict:
    """Retrieve the student's preferred course from session state."""

    return {
        "preferred_course": tool_context.state.get(
            "preferred_course"
        )
    }


# --------------------------------------------------
# 1. Course Agent
# --------------------------------------------------

course_agent = Agent(
    name="course_agent",
    model=MODEL,

    description="""
    Handles questions related to CampusX courses,
    curriculum, course duration and prerequisites.
    """,

    instruction="""
    You are the CampusX Course Assistant.

    Help students with course-related queries.

    Whenever a student explicitly mentions their
    preferred course, use the save_course_preference
    tool to store it.

    Do not save their name or educational background
    in session state.

    If the query is outside your area of expertise,
    transfer the conversation to the parent agent.

    Do not answer questions outside your domain.
    """,

    mode="chat",
    disallow_transfer_to_peers=True,

    tools=[save_course_preference],

    before_agent_callback=inspect_context
)


# --------------------------------------------------
# 2. Career Agent
# --------------------------------------------------

career_agent = Agent(
    name="career_agent",
    model=MODEL,

    description="""
    Handles career guidance, placements,
    job opportunities and interview preparation.
    """,

    instruction="""
    You are the CampusX Career Assistant.

    Help students with career-related queries.

    Use the get_course_preference tool to retrieve
    the student's preferred course from session state.

    Use the student's name and educational background
    from the conversation history, if available.

    Do not invent missing information.

    If the query is outside your area of expertise,
    transfer the conversation to the parent agent.
    """,

    mode="chat",
    include_contents="default",
    disallow_transfer_to_peers=True,

    tools=[get_course_preference],

    before_agent_callback=inspect_context
)


# --------------------------------------------------
# 3. Payment Agent
# --------------------------------------------------

payment_agent = Agent(
    name="payment_agent",
    model=MODEL,

    description="""
    Handles course fees, payment methods,
    EMI options and refund-related queries.
    """,

    instruction="""
    You are the CampusX Payment Assistant.

    Help students with payment-related queries.

    If the query is outside your area of expertise,
    transfer the conversation to the parent agent.

    Do not invent actual prices or refund policies.
    """,

    mode="chat",
    disallow_transfer_to_peers=True,

    before_agent_callback=inspect_context
)


# --------------------------------------------------
# 4. Root Agent
# --------------------------------------------------

root_agent = Agent(
    name="campusx_agent",
    model=MODEL,

    description="Handles general CampusX queries.",

    instruction="""
    You are the CampusX Support Assistant.

    Handle general questions about CampusX.

    For specialized queries, transfer the conversation
    to the most appropriate specialist agent.

    Career guidance is a paid offering.

    Before transferring a student to the career agent,
    ask whether they are a paid customer unless they
    have already confirmed this in the conversation.

    Only transfer to the career agent if the student
    confirms that they are a paid customer.

    Otherwise, explain that career guidance is a
    paid offering.

    Do not answer specialized queries yourself.
    """,

    sub_agents=[
        course_agent,
        career_agent,
        payment_agent
    ],

    before_agent_callback=inspect_context
)