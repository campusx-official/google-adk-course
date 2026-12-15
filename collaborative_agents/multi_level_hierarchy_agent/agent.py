from google.adk.agents import Agent


# Level 3 - Specialist agents

course_agent = Agent(
    name="course_agent",
    model="gemini-3.5-flash",
    description="Provides course information and recommendations.",
    instruction="Help students select suitable courses.",
    mode='chat',
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True
)

career_agent = Agent(
    name="career_agent",
    model="gemini-3.5-flash",
    description="Provides career guidance.",
    instruction="Help students plan their careers."
)

refund_agent = Agent(
    name="refund_agent",
    model="gemini-3.5-flash",
    description="Handles refund requests.",
    instruction="Assist students with refund-related queries."
)

payment_agent = Agent(
    name="payment_agent",
    model="gemini-3.5-flash",
    description="Handles payments and billing.",
    instruction="Assist students with payment-related queries."
)


# Level 2 - Sub-coordinators

academic_coordinator = Agent(
    name="academic_coordinator",
    model="gemini-3.5-flash",
    description="Handles academic and career-related queries.",
    instruction="Delegate academic queries to suitable specialists.",
    sub_agents=[course_agent, career_agent]
)

operations_coordinator = Agent(
    name="operations_coordinator",
    model="gemini-3.5-flash",
    description="Handles payments and refund-related queries.",
    instruction="Delegate operational queries to suitable specialists.",
    sub_agents=[refund_agent, payment_agent]
)


# Level 1 - Root agent

root_agent = Agent(
    name="campusx_coordinator",
    model="gemini-3.5-flash",
    description="Main coordinator for CampusX student support.",
    instruction="Understand student queries and delegate appropriately.",
    sub_agents=[
        academic_coordinator,
        operations_coordinator
    ]
)