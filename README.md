# Google ADK Course

Example agents built with Google's [Agent Development Kit (ADK)](https://google.github.io/adk-docs/) for the CampusX course. The examples start with a single built-in tool and build up to MCP servers, sessions, state, memory, callbacks, streaming, graph workflows and multi-agent systems.

## Examples

### Tools

| Folder | What it shows |
| --- | --- |
| `google_agent` | Web search with ADK's built-in `google_search` tool |
| `code_execution_agent` | Writing and running Python with `BuiltInCodeExecutor` |
| `campusx_bot` | Same setup as `code_execution_agent` |
| `world_clock_agent` | A custom function tool (`get_current_time`) for time in any time zone |
| `tavily_search_agent` | Using a LangChain tool (Tavily search) in ADK through `LangchainTool` |
| `combined_tool_agent` | One agent with a function tool, Google Search, code execution and Tavily together |
| `campusx_refund_agent` | A course refund assistant that reads and writes a SQLite database and keeps state between turns |

### Structured output

| Folder | What it shows |
| --- | --- |
| `structured_output_agent` | Pulls a student's name, email, courses of interest and budget out of an enquiry message |
| `ticket_classifier_agent` | Sorts support messages into a ticket with category, urgency and whether a human is needed |

### MCP

| Folder | What it shows |
| --- | --- |
| `mcp_agent` | Connecting to the filesystem MCP server (local, stdio) and the GitHub MCP server (remote, HTTP) with `McpToolset` |
| `coding_agent` | A coding agent with three MCP servers, including a custom shell server, and approval prompts for risky tools. See [`coding_agent/README.md`](coding_agent/README.md) |

### Sessions, state and memory

| Folder | What it shows |
| --- | --- |
| `session_runner_demo` | Running an agent from a script with `Runner` and `InMemorySessionService` |
| `runner_chatbot_demo` | A Streamlit chat app with multiple chats, stored in SQLite with `DatabaseSessionService` |
| `state_demo` | Setting session state at creation and per message with `state_delta`, and reading it in tools |
| `cafe_agent` | State scopes: `user:` (kept across sessions), `app:` (shared by everyone) and plain session state |
| `memory_demo` | Long-term memory with `load_memory`, using `SqliteMemoryService` locally or Vertex AI Memory Bank |

### Callbacks

| Folder | What it shows |
| --- | --- |
| `callbacks_demo` | `before_tool_callback` and `after_tool_callback`: skipping a tool, changing its arguments and overriding its result |
| `campusx_callbacks_bot` | A student support bot that uses callbacks for state setup, personalization, authorization, caching, rate limiting and a guardrail |

### Streaming

| Folder | What it shows |
| --- | --- |
| `streaming_demo` | Streaming replies piece by piece with `StreamingMode.SSE`, and a streaming tool that sends progress updates while it runs. Includes a terminal script and a Streamlit chat app |

### Graph workflows

| Folder | What it shows |
| --- | --- |
| `graph_workflows/maths_workflow` | The simplest graph: three plain Python functions run one after another, with no model |
| `graph_workflows/city_workflow` | A sequence that mixes agents and functions, and passes values between nodes through state |
| `graph_workflows/ticket_workflow` | Conditional routing: a classifier picks a category and the ticket goes to the matching support agent |
| `graph_workflows/feedback_workflow` | Parallel branches: three agents analyse the same feedback at once, and a `JoinNode` combines their results |
| `graph_workflows/writer_reviewer_workflow` | A loop: a writer revises an article until the reviewer scores it 8 or more, or 3 revisions are reached |

### Collaborative agents

| Folder | What it shows |
| --- | --- |
| `collaborative_agents/flat_hierarchy_agent` | A coordinator agent with three specialist `sub_agents` (course, refund, support) that it hands queries to |
| `collaborative_agents/multi_level_hierarchy_agent` | A three-level tree: the root hands off to an academic or operations coordinator, which hands off to a specialist. Includes a script that walks the tree |

The graph workflows use the `gemini-flash-latest` model. All other agents use `gemini-3.5-flash`.

## Setup

Requires Python 3.11+. The MCP examples also need Node.js 18+ for `npx`.

```bash
git clone https://github.com/campusx-official/google-adk-course.git
cd google-adk-course

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### API keys

Each agent folder reads its own `.env` file. These files are not committed, so create one in each agent folder you want to run:

```env
GOOGLE_GENAI_USE_ENTERPRISE=FALSE
GOOGLE_API_KEY=your-gemini-api-key
```

Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

Some examples need extra keys in the same `.env`:

| Folder | Extra keys |
| --- | --- |
| `tavily_search_agent`, `combined_tool_agent` | `TAVILY_API_KEY` from [tavily.com](https://tavily.com) |
| `mcp_agent` | `GITHUB_TOKEN`, a GitHub personal access token |
| `coding_agent` | `GITHUB_PAT` (optional), a fine-grained GitHub token |
| `memory_demo` (Memory Bank only) | `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, `MEMORY_BANK_ID` |

For the graph workflows, the `.env` goes in each workflow folder, for example `graph_workflows/ticket_workflow/.env`. `maths_workflow` doesn't call a model, so it doesn't need one.

For the collaborative agents, the `.env` goes in each agent folder, for example `collaborative_agents/flat_hierarchy_agent/.env`.

For the script-based demos, the `.env` goes in the inner agent folder, for example `state_demo/state_agent/.env` or `streaming_demo/streaming_bot/.env`.

## Running an agent

From the repository root:

```bash
adk web                     # browser UI; pick an agent from the dropdown
adk run world_clock_agent   # chat in the terminal
```

## Refund agent

`campusx_refund_agent` needs its sample database before the first run:

```bash
python campusx_refund_agent/setup_database.py
```

This creates `campusx_refund_agent/campusx.db` with sample courses, students and purchases. The script won't overwrite an existing database; delete `campusx.db` and run it again to reset the data.

Try it with one of the sample student emails, such as `rahul@example.com` or `priya@example.com`.

The agent's tools are in `campusx_refund_agent/tools.py`:

- `get_refund_policy` returns the refund rules: within 7 days of purchase and no more than 20% of the course completed
- `identify_student` looks up a student by email and remembers them for the conversation
- `get_my_enrollments` lists the student's purchases
- `check_refund_eligibility` checks one purchase against the policy
- `request_refund` creates a refund request
- `get_refund_status` shows the status of a refund

This is a demo. No real payments are made.

## Structured output agents

`structured_output_agent` and `ticket_classifier_agent` don't reply in free text. Each one defines a Pydantic model and passes it to the agent as `output_schema`, so every reply is JSON that matches the model. The result is also saved in session state under `output_key`.

| Agent | Schema | State key | Fields |
| --- | --- | --- | --- |
| `structured_output_agent` | `Enquiry` | `enquiry` | `name`, `email`, `interested_in` (GenAI, Data Science, MLOps, Deep Learning, Other), `budget_inr` |
| `ticket_classifier_agent` | `Ticket` | `ticket` | `category` (refund, technical, course_query, payment, other), `urgency` (low, medium, high), `needs_human` |

Example messages to try:

- Enquiry: `Hi, I'm rahul sharma (rahul@example.com). I want to learn GenAI and MLOps, budget around 15k.`
- Ticket: `I paid twice for the Data Science course and nobody is replying. Please fix this now!`

## MCP agents

`mcp_agent` gives the agent the filesystem MCP server, limited to `mcp_agent/files/`, and the remote GitHub MCP server. The first run downloads the filesystem server through `npx`, so it can take a moment.

`coding_agent` has its own setup and lesson prompts in [`coding_agent/README.md`](coding_agent/README.md).

## Script-based demos

These demos run an agent from Python code with a `Runner`, instead of through `adk web`. Run each one from inside its folder:

```bash
cd session_runner_demo && python run_agent.py
cd state_demo && python run_agent.py
```

`runner_chatbot_demo` is a Streamlit app:

```bash
cd runner_chatbot_demo && streamlit run app.py
```

Chats are saved in `runner_chatbot_demo/sessions.db`, so they're still there after a restart.

`cafe_agent` runs in `adk web`. Tell it your name and diet, place an order, then start a new session: it still knows your name and diet (`user:` state), but the order starts empty (session state).

## Memory demo

`memory_demo/memory_agent` searches past conversations with the `load_memory` tool and saves each conversation to memory with an `after_agent_callback`.

```bash
cd memory_demo
python run_agent.py               # local memory, stored in cafe_memory.db
```

To use Vertex AI Memory Bank instead, set `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` in `memory_agent/.env`, then:

```bash
python create_memory_bank.py      # run once; prints the MEMORY_BANK_ID to add to .env
python run_agent_memory_bank.py
python view_memories.py           # list stored memories
python delete_memories.py         # clear them
```

`view_memories.py` and `delete_memories.py` have the project, location and Memory Bank ID written at the top of the file. Change them to your own before running.

## Callbacks

`callbacks_demo` is a course price agent with one tool, `get_course_price`. Its callbacks print what they do, so watch the terminal while you chat:

| Ask about | Callback | What happens |
| --- | --- | --- |
| SQL | `before_tool` | The tool is skipped and a "currently unavailable" result is returned |
| Data Science | `before_tool` | The argument is changed to "Advanced Data Science" before the tool runs |
| Machine Learning | `after_tool` | The tool runs, then its price is replaced with a discounted one |
| Anything else | none | The tool runs normally |

`campusx_callbacks_bot` is a support bot with mock data in `tools.py` and all callbacks in `callbacks.py`:

| Callback | Type | What it does |
| --- | --- | --- |
| `initialize_student` | before agent | Sets the logged-in student (Rahul, `rahul@example.com`) and a ticket counter in state |
| `inject_personalization` | before model | Adds the student's name and email to the model's instructions |
| `check_competitor_guardrail` | before model | Answers directly, without calling the model, if the message names a competitor |
| `check_authorization` | before tool | Blocks enrollment lookups for any email other than the student's own |
| `check_course_cache` / `save_course_cache` | before / after tool | Caches the course list in state so the tool runs only once |
| `check_ticket_limit` / `update_ticket_count` | before / after tool | Allows one support ticket per session |

Things to try: "What courses do you have?" twice (the second answer comes from the cache), "Show enrollments for priya@example.com" (blocked), and asking for two support tickets (the second is refused).

## Streaming demo

`streaming_demo/streaming_bot` is a chatbot with one tool, `get_weather`. The tool is an async generator: each `yield Event(message=..., partial=True)` sends a progress update to the user straight away, and the final `yield` of a dict is the result the model sees. The weather data is made up.

Streaming is turned on by passing `run_config=RunConfig(streaming_mode=StreamingMode.SSE)` to `runner.run()`. The reply then arrives as many events with `partial=True`, each holding a piece of text.

Run it from inside the folder:

```bash
cd streaming_demo
python run_stream.py        # prints the reply in the terminal as it arrives
streamlit run app.py        # chat app that streams the reply with st.write_stream
```

`run_stream.py` asks for the weather in Delhi and three things to do there, so you see a tool call and a streamed reply. It also has an `ask()` function that waits for the whole reply, for comparison.

In `app.py`, text from the model is streamed into the chat, while tool calls and the tool's progress updates are shown as toasts. Try "What's the weather in Delhi?"

## Graph workflows

The examples in `graph_workflows/` build a `Workflow` out of nodes joined by `edges`, instead of a single agent. A node can be an `Agent` or a plain Python function. Each node gets the previous node's output as `node_input`.

The workflows are one folder deeper than the other examples, so point `adk web` or `adk run` at that folder:

```bash
adk web graph_workflows                      # pick a workflow from the dropdown
adk run graph_workflows/maths_workflow
```

How each workflow is built:

| Workflow | Pattern | How it works |
| --- | --- | --- |
| `maths_workflow` | Sequence | `(START, double, add_ten, square)`. Send a number such as `5` and get back `400` |
| `city_workflow` | Sequence with state | An agent names a random city, a function saves it to state with `Event(state=...)`, another agent writes a fact about it, and a last function reads `city` and `time_info` from state to build a report. The time is fixed at 10:10 AM |
| `ticket_workflow` | Routing | `ticket_classifier` returns a `Ticket` (`output_schema`). `route_ticket` returns `Event(route=category)`, and the edge `(route_ticket, {"technical": ..., "billing": ..., "general": ...})` sends it to that agent |
| `feedback_workflow` | Fan-out, fan-in | Three edges from `START` run the sentiment, issue and suggestion agents in parallel. All three lead to a `JoinNode`, which waits for them and passes their outputs to `report_agent` |
| `writer_reviewer_workflow` | Loop | `reviewer_agent` returns a `Review` with a score from 0 to 10. `route_review` sends it back to `writer_agent` on the `revise` route, counting revisions in state, or on to `display_article` on the `finish` route |

Things to try:

- `ticket_workflow`: "I was charged twice for the GenAI course" (billing) or "The videos won't play on my laptop" (technical)
- `feedback_workflow`: "The content was great but the videos were too long and the assignments had no solutions"
- `writer_reviewer_workflow`: a topic such as "Why vector databases matter for RAG"

## Collaborative agents

The examples in `collaborative_agents/` split the work between several agents. An agent passed in another agent's `sub_agents` list becomes its child, and the parent can hand the conversation to a child based on the child's `description`. The agents here have short instructions and no tools, so they only show how the hand-off works.

Like the graph workflows, they are one folder deeper, so point `adk web` or `adk run` at that folder:

```bash
adk web collaborative_agents
adk run collaborative_agents/flat_hierarchy_agent
```

| Agent | Structure |
| --- | --- |
| `flat_hierarchy_agent` | `campusx_coordinator` → `course_agent`, `refund_agent`, `support_agent` |
| `multi_level_hierarchy_agent` | `campusx_coordinator` → `academic_coordinator` (`course_agent`, `career_agent`) and `operations_coordinator` (`refund_agent`, `payment_agent`) |

Things to try: "Which course should I take to get into GenAI?" (course), "I want a refund for the Data Science course" (refund) or "My payment failed twice" (payment, in the multi-level agent). The `adk web` events panel shows which agent answered.

`multi_level_hierarchy_agent/explore_hierarchy.py` doesn't call a model. It builds the tree and shows how to move around it:

- printing the whole tree by following `sub_agents`
- `find_agent(name)`, which searches only the agent's own subtree and returns `None` if the name isn't there
- `parent_agent`, which is `None` for the root
- `root_agent`, the top of the tree from any agent

Run it from inside its folder, since it imports `agent.py` directly:

```bash
cd collaborative_agents/multi_level_hierarchy_agent && python explore_hierarchy.py
```
