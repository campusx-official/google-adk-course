
from google.adk import Workflow
from google.adk.workflow import START 


def double(node_input: str) -> int:
    return int(node_input) * 2


def add_ten(node_input: int) -> int:
    return node_input + 10


def square(node_input: int) -> int:
    return node_input ** 2


root_agent = Workflow(
    name="math_workflow",
    edges=[
        (START, double, add_ten, square)
    ]
)