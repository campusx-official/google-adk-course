from google.adk import Agent, Workflow, Event


# Node 1: Generate a random city
city_generator_agent = Agent(
    name="city_generator_agent",
    model="gemini-flash-latest",
    instruction="Return the name of a random city. Return only the name.",
)


# Node 2: Look up the time and update state
def lookup_time_function(node_input: str):

    return Event(output=node_input, state={"city": node_input, "time_info": "10:10 AM"})


# Node 3: Generate an interesting fact
city_fact_agent = Agent(
    name="city_fact_agent",
    model="gemini-flash-latest",
    instruction="Return one interesting fact about the provided city.",
)


# Node 4: Build the final report
def build_report_function(node_input: str, city: str = "", time_info: str = ""):

    report = (
        f"City: {city}\n"
        f"Local Time: {time_info}\n"
        f"Interesting Fact: {node_input}"
    )

    return Event(message=report)


# Define the workflow
root_agent = Workflow(
    name="root_agent",
    edges=[
        (
            "START",
            city_generator_agent,
            lookup_time_function,
            city_fact_agent,
            build_report_function
        )
    ],
)