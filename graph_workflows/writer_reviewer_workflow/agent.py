from google.adk import Agent, Workflow, Event
from pydantic import BaseModel, Field


MAX_REVISIONS = 3


# Define the review schema
class Review(BaseModel):
    article: str
    score: int = Field(ge=0, le=10)
    feedback: str


# Node 1: Generate or revise an article
writer_agent = Agent(
    name="writer_agent",
    model="gemini-flash-latest",
    instruction="""
    You are a professional article writer.

    If you receive a topic, write a short article on it.

    If you receive an existing article along with feedback,
    revise the article by incorporating the feedback.

    Return only the article.
    """,
)


# Node 2: Review the article
reviewer_agent = Agent(
    name="reviewer_agent",
    model="gemini-flash-latest",
    instruction="""
    You are a strict article reviewer.

    Evaluate the provided article based on:
    - Clarity
    - Accuracy
    - Structure
    - Depth
    - Readability

    Assign an overall score between 0 and 10.
    Provide actionable feedback for improvement.
    Include the original article unchanged in your output.
    """,
    output_schema=Review,
)


# Node 3: Decide whether to revise or finish
def route_review(node_input: Review, revision_count: int = 0):

    if (node_input.score >= 8 or revision_count >= MAX_REVISIONS):
        return Event(route="finish", output=node_input)

    return Event(
        route="revise",
        output=node_input,
        state={
            "revision_count": revision_count + 1
        }
    )


# Node 4: Display the final article
def display_article(node_input: Review, revision_count: int = 0):

    status = ("Article approved" if node_input.score >= 8 else "Maximum revisions reached")

    return Event(
        message=(
            f"{node_input.article}\n\n"
            f"Status: {status}\n"
            f"Quality Score: {node_input.score}/10\n"
            f"Total Revisions: {revision_count}"
        ),
        state={"revision_count": 0}
    )


# Define the iterative workflow
root_agent = Workflow(
    name="article_refinement_workflow",
    edges=[
        ("START", writer_agent, reviewer_agent, route_review),

        (route_review, {
            "revise": writer_agent,
            "finish": display_article
        })
    ],
)