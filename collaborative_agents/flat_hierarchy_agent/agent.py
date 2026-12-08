from google.adk.agents import Agent

course_agent = Agent(
    name="course_agent",
    model="gemini-3.5-flash",
    description="Handles course information and recommendations.",
    instruction="Help students find suitable CampusX courses."
)

refund_agent = Agent(
    name="refund_agent",
    model="gemini-3.5-flash",
    description="Handles refund-related queries.",
    instruction="Assist students with refund-related questions."
)

support_agent = Agent(
    name="support_agent",
    model="gemini-3.5-flash",
    description="Handles technical support queries.",
    instruction="Help students resolve technical issues."
)

root_agent = Agent(
    name="campusx_coordinator",
    model="gemini-3.5-flash",
    description="Main coordinator for CampusX student support.",
    instruction="Understand student queries and delegate to suitable agents.",
    sub_agents=[
        course_agent,
        refund_agent,
        support_agent
    ]
)