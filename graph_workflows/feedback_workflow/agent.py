from google.adk import Agent, Workflow, Event
from google.adk.workflow import JoinNode


# Node 1A: Sentiment Analysis
sentiment_agent = Agent(
    name="sentiment_agent",
    model="gemini-flash-latest",
    instruction="""
    Analyze the sentiment of the student's feedback.

    Classify it as positive, negative, neutral or mixed.
    Provide a brief justification.
    """,
)


# Node 1B: Issue Extraction
issue_agent = Agent(
    name="issue_agent",
    model="gemini-flash-latest",
    instruction="""
    Identify the problems and complaints mentioned
    in the student's feedback.

    Do not invent any additional problems.
    """,
)


# Node 1C: Suggestion Extraction
suggestion_agent = Agent(
    name="suggestion_agent",
    model="gemini-flash-latest",
    instruction="""
    Extract actionable suggestions for improving
    the course based on the student's feedback.
    """,
)


# Node 2: Combine parallel outputs
join_node = JoinNode(name="join_node")


# Node 3: Generate consolidated report
report_agent = Agent(
    name="report_agent",
    model="gemini-flash-latest",
    instruction="""
    You are a CampusX course quality analyst.

    You will receive sentiment analysis, extracted issues
    and improvement suggestions.

    Combine them into a well-structured feedback report.
    """,
)


# Define the parallel workflow
root_agent = Workflow(
    name="feedback_analysis_workflow",
    edges=[
        # fan-out
        ("START", sentiment_agent, join_node),
        ("START", issue_agent, join_node),
        ("START", suggestion_agent, join_node),

        # fan-in
        (join_node, report_agent)
    ],
)