from google.adk.agents import Agent

MODEL = "gemini-3.5-flash"


# --------------------------------------------------
# 1. Code Reviewer Agent
# --------------------------------------------------

code_reviewer = Agent(
    name="code_reviewer",
    model=MODEL,

    description="""
    Reviews Python code to identify bugs, logical
    errors, missing edge cases and potential
    improvements.
    """,

    instruction="""
    You are an expert Python code reviewer.

    You will receive problem requirements and
    a proposed implementation.

    Review the implementation for:

    1. Logical correctness
    2. Potential bugs
    3. Missing edge cases
    4. Time and space complexity
    5. Code quality

    Return actionable review feedback.

    Do not rewrite the entire solution.
    Your responsibility is code review only.
    """,

    mode="single_turn"
)


# --------------------------------------------------
# 2. Software Developer Agent
# --------------------------------------------------

root_agent = Agent(
    name="software_developer",
    model=MODEL,

    description="""
    Designs and implements Python solutions
    based on user requirements.
    """,

    instruction="""
    You are an expert Python software developer.

    For every coding task, follow these steps:

    Step 1:
    Understand the user's requirements.

    Step 2:
    Design and write an initial implementation
    yourself.

    Step 3:
    Delegate the code review task to code_reviewer.

    Pass both the original problem requirements
    and your initial implementation.

    Step 4:
    Analyze the review feedback and revise
    your implementation wherever necessary.

    Step 5:
    Present the final improved implementation
    along with an explanation to the user.

    Never delegate the entire coding task.
    Delegate only the code review.
    """,

    sub_agents=[code_reviewer]
)