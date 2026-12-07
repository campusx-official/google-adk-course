from google.adk import Agent, Workflow, Event
from pydantic import BaseModel
from typing import Literal


# Define the structured output schema
class Ticket(BaseModel):
    category: Literal["technical", "billing", "general"]
    query: str


# Node 1: Classify the incoming ticket
ticket_classifier = Agent(
    name="ticket_classifier",
    model="gemini-flash-latest",
    instruction="""
    Classify the student's query into one of these categories:

    technical: Login issues, video playback, website errors.
    billing: Payments, refunds, invoices, purchase issues.
    general: Course information, curriculum, prerequisites.

    Preserve the original student query.
    """,
    output_schema=Ticket,
)


# Node 2: Route the ticket
def route_ticket(node_input: Ticket):

    return Event(
        route=node_input.category,
        output=node_input
    )


# Node 3A: Technical support
technical_agent = Agent(
    name="technical_agent",
    model="gemini-flash-latest",
    input_schema=Ticket,
    instruction="""
    You are a CampusX technical support specialist.

    Understand the student's technical issue and provide
    step-by-step troubleshooting instructions.
    """,
)


# Node 3B: Billing support
billing_agent = Agent(
    name="billing_agent",
    model="gemini-flash-latest",
    input_schema=Ticket,
    instruction="""
    You are a CampusX billing support specialist.

    Help the student with their payment or refund issue.
    Ask for relevant transaction details if required.
    Do not invent payment or refund status.
    """,
)


# Node 3C: General support
general_agent = Agent(
    name="general_agent",
    model="gemini-flash-latest",
    input_schema=Ticket,
    instruction="""
    You are a CampusX general support specialist.

    Help the student with course-related queries.
    Do not invent course details or policies.
    """,
)


# Define the conditional workflow
root_agent = Workflow(
    name="ticket_routing_workflow",
    edges=[
        ("START", ticket_classifier, route_ticket),

        (route_ticket, {
            "technical": technical_agent,
            "billing": billing_agent,
            "general": general_agent
        })
    ],
)