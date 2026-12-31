# LangChain Agents, Search Agents & Structured Output
## Screenshot-rich course notes

> **Source:** Supplied S3 video screenshots and aligned transcript.  
> **Coverage:** This document follows the concepts and demonstrations present in the supplied material. Timestamps are approximate video positions. Screenshots are stored in the adjacent `screenshots/` folder; keep that folder beside this Markdown file so the images render correctly.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain what an AI agent is and how it differs from a fixed chain.
2. Describe the ReAct (Reasoning + Acting) loop.
3. Explain why tools give an LLM external capabilities.
4. Understand the evolution of LangChain agent implementations.
5. Build a basic search agent using `create_agent`, an LLM, and tools.
6. Explain the tool-calling execution cycle and the message objects it produces.
7. Trace an agent run in LangSmith.
8. Connect a search agent to Tavily and understand the vendor-provided integration.
9. Make an agent return predictable structured data using Pydantic.
10. Distinguish provider strategy from tool strategy for structured output.

---

# 1. What is an AI agent? (approx. 00:00–02:27)

An **AI agent** is a software system that uses an LLM as a reasoning engine to decide what actions to take and then executes those actions.

The important distinction is that an agent's LLM decides **what should happen next**. It is not merely generating text inside a sequence of steps that a developer has already fixed.

## 1.1 Chain vs. agent

| Traditional chain | Agent |
|---|---|
| The developer defines the control flow. | The LLM dynamically decides the next action. |
| Steps run in a predetermined sequence. | The agent chooses which tool or step is needed for the task. |
| The LLM may summarize or generate text inside a step. | The LLM is responsible for deciding what to do next. |
| The next step is known from the programmed workflow. | The next step depends on the LLM's reasoning and the information available. |

**Key takeaway:** An LLM can be used in a chain without making that chain an agent. The defining feature of an agent is the LLM's decision-making over the next action.

![Chain versus agent](screenshots/frame_0090.jpg)

## 1.2 Why tools matter

A common real-world form of an agent is an LLM equipped with tools. Tools give the model capabilities beyond producing a text response.

Examples mentioned in the lesson:

- Make an API call.
- Search the internet.
- Read from a database.
- Write or execute code.
- Run a Python function prepared by the developer.

The LLM can therefore decide when it needs an external capability, ask the runtime to execute the relevant tool, and use the result to continue solving the task.

**Analogy:** A person may know how to reason about a task, but may need a phone, calculator, browser, or database to complete it. Tools play a similar role for an LLM.

---

# 2. ReAct agent architecture (approx. 02:27–04:12)

**ReAct** stands for **Reasoning and Acting**. The lesson describes it as an agent architecture that combines the reasoning ability of an LLM with actions performed through tools.

The high-level cycle is:

1. **Reason:** The LLM considers the problem and decides what needs to happen.
2. **Act:** The LLM selects an action, usually by choosing a tool and providing its arguments.
3. **Execute:** The agent runtime executes the selected tool.
4. **Observe:** The tool's result is returned to the agent.
5. **Repeat or finish:** The LLM reasons again, possibly selecting another tool, or returns the final answer.

This is an iterative loop. It continues until the task is complete.

![ReAct agent architecture](screenshots/frame_0160.jpg)

## 2.1 What is a tool?

A **tool** is an ability/function made available to an agent. The developer writes the implementation, so the possible actions are not limited to a fixed set of built-in capabilities.

For example, a tool can:

- Call an external API.
- Query a database.
- Search the web.
- Execute developer-written Python code.

The LLM does not directly perform the external operation merely by deciding to call a tool. It produces a tool-call request; the agent runtime executes the function and returns its result.

## 2.2 ReAct and LangChain

The lesson identifies LangChain and LangGraph as providing ways to create and customize ReAct-style agents. Such agents can invoke tools, handle workflows, and maintain state over longer-running tasks.

---

# 3. Agent implementation evolution (approx. 04:12–12:00)

The lesson outlines how LangChain agent implementations evolved:

1. **Original LangChain ReAct agent:** Relied on ReAct prompting. The model reasoned about actions and observations in a text-based format.
2. **Tool-calling agents:** As models gained native function/tool-calling capabilities, agents moved from prompt-based tool selection to structured tool calls. This made tool execution more reliable and efficient.
3. **LangGraph ReAct agent:** Rebuilt the agent on LangGraph's lower-level orchestration framework, adding capabilities such as durable execution, persistence, and fine-grained control for production applications.
4. **LangChain 1.0 `create_agent`:** Introduced a clean, high-level interface powered by the LangGraph ReAct agent under the hood.

The teaching plan described in the lesson is to start with the modern `create_agent` interface, then move back through earlier implementations to understand how the architecture works internally.

![Evolution of ReAct agents](screenshots/frame_0650.jpg)

**Important distinction:** `create_agent` is the convenient high-level interface; LangGraph supplies the underlying orchestration/runtime in the implementation described by the instructor.

---

# 4. Search-agent demonstration and grounding (approx. 05:30–08:00)

The instructor demonstrates the idea using a chat application with web search enabled.

The example request is to find three AI-engineer job postings related to LangChain in the Bay Area on LinkedIn and list their details.

The demonstrated workflow is:

1. The user submits a request.
2. The agent determines that web search is needed.
3. It searches for relevant pages.
4. It reads and processes the results.
5. It returns a response with source URLs.

The demonstration highlights two useful properties:

- **Tool use:** The model can decide that it needs search rather than answering only from its internal knowledge.
- **Grounding:** Source URLs let the user inspect where the answer came from. The instructor describes this as important for building trust.

The user interface may also reflect the agent's activity while it is working (the instructor calls attention to generative UI).

---

# 5. Preparing the Python search-agent project (approx. 12:00–19:00)

The instructor creates a simple Python project using `uv`.

## 5.1 Project initialization and packages

The lesson uses:

- `uv init --no-package` to create a simple project rather than a packaged project.
- `langchain` for the agent interface.
- `langchain-openai` for the OpenAI chat model integration.
- `langchain-tavily` for the LangChain integration with Tavily.
- `tavily-python` for the original Tavily Python SDK, used in the custom-tool demonstration.
- `python-dotenv` to load environment variables from `.env`.
- `black` and `isort` for formatting and import organization.

The instructor notes that `uv.lock` records the resolved dependency versions.

> Package names and APIs can change across versions. The list above records the packages named in the supplied lesson rather than asserting that it is a current installation guide.

## 5.2 Environment variables

The `.env` file shown in the lesson contains credentials/settings for:

- OpenAI API access.
- LangSmith tracing (`LANGSMITH_TRACING` set to true).
- LangSmith API key.
- LangSmith project name (the example project is named `search agent`).
- Tavily API key.

The Tavily integration looks for the environment variable named:

```env
TAVILY_API_KEY=your_tavily_api_key
```

Keep real API keys private. Do not commit `.env` or paste credentials into source control.

## 5.3 What is Tavily?

Tavily is introduced as a third-party service that gives agents web-search capabilities. The instructor also mentions other Tavily services such as crawl, map, and extract, which are relevant to other course sections.

The lesson uses Tavily because it provides a search API and a LangChain integration, allowing search to be exposed as a tool.

---

# 6. Creating a tool in LangChain (approx. 19:00–25:40)

A tool begins as an ordinary Python function. LangChain's `@tool` decorator converts it into a LangChain tool that can be supplied to an agent.

## 6.1 Tool definition

The example tool is a search function that accepts a query and returns a search result.

A simplified version of the initial demonstration:

```python
from langchain.tools import tool

@tool
def search(query: str) -> str:
    """Search the internet for the given query and return the search result."""
    print(query)
    return "Tokyo weather is sunny"
```

At this stage, the function returns a **static string**. It is a deliberately simple placeholder so the lesson can demonstrate the agent/tool interaction before connecting a real search service.

## 6.2 Why names, type hints, and docstrings matter

The instructor emphasizes that these are not merely code documentation:

- **Tool name:** Identifies the capability.
- **Argument names:** Tell the model what inputs the tool accepts.
- **Type hints:** Describe the expected argument and return types.
- **Docstring/description:** Explains what the tool does and when it should be used.

LangChain formats this metadata so it can be supplied to the LLM. The LLM uses the description and argument schema to decide whether the tool is relevant and what arguments to provide.

**Best practice from the lesson:** Make tool descriptions explicit and unambiguous. A vague description makes it harder for the model to select the right tool and construct useful arguments.

## 6.3 Function calling

The lesson introduces **function calling** as the model capability that enables structured tool-call requests.

Instead of returning only ordinary text, an LLM can return a special response indicating:

- Which function/tool it wants to call.
- Which arguments should be passed to it.

The model's tool-call response is a **request/decision**, not the actual execution of the Python function. The agent runtime performs the execution.

---

# 7. Creating and invoking the agent (approx. 25:40–29:00)

The instructor explains that the minimum ingredients for the agent are:

1. An LLM (the reasoning engine).
2. A list of tools the agent is allowed to use.

The example initializes a chat model, creates a tools list containing the search tool, and passes both to the agent creation function.

Conceptually:

```python
from langchain import create_agent
from langchain_openai import ChatOpenAI

model = ChatOpenAI()
tools = [search]

agent = create_agent(
    model=model,
    tools=tools,
)
```

The agent can then be invoked with a messages input. The lesson uses a human message asking:

```text
What's the weather in Tokyo?
```

The input is supplied under the `messages` key. The instructor notes that LangChain can accept a single message in this example and cast it to a list internally; explicitly passing a list is also valid.

A simplified invocation shape:

```python
result = agent.invoke({
    "messages": [
        {"role": "user", "content": "What's the weather in Tokyo?"}
    ]
})
```

The returned result contains the conversation messages. The first is the user's input; the last is the final AI response. Between them are the tool-call and tool-result messages.

![Agent and tool concept](screenshots/frame_1250.jpg)

---

# 8. What happens inside an agent run? (approx. 29:00–38:00)

The lesson uses the static Tokyo-weather tool to make the execution sequence visible.

## 8.1 The execution cycle

1. **User input:** The user asks, “What's the weather in Tokyo?”
2. **First LLM call:** LangGraph sends the user message to the LLM, together with information about the tools available to it.
3. **Tool decision:** The LLM decides to call the `search` tool and produces the tool name and arguments.
4. **Tool execution:** The agent runtime invokes the Python function with those arguments.
5. **Tool result:** The function returns `Tokyo weather is sunny`.
6. **Second LLM call:** The runtime sends the conversation context back to the LLM, including the original user request, the tool-call decision, and the tool result.
7. **Final answer:** The LLM now has the information it needs and responds that the weather in Tokyo is sunny.

![Execution trace and messages](screenshots/frame_2000.jpg)

## 8.2 Reasoning engine vs. execution runtime

The instructor separates two responsibilities:

- **Reasoning engine (LLM):** Decides which tool to call and with which arguments.
- **Agent execution runtime (LangGraph in this example):** Actually invokes the tool, obtains its result, and coordinates the next model call.

This distinction is essential. The LLM does not itself run the Python function simply because it emitted a tool call.

## 8.3 Message types

The returned message sequence demonstrates these objects:

| Message | Purpose |
|---|---|
| `HumanMessage` | Represents the user's input. |
| `AIMessage` with tool calls | Represents the model's decision/request to call a tool, including tool name and arguments. |
| `ToolMessage` | Represents the result returned by executing a tool. |
| Final `AIMessage` | Contains the model's user-facing answer after it has received the tool result. |

The instructor points out that the final LLM call may decide **not** to call another tool. When it has enough information, it returns an answer instead.

![Message sequence in the debugger](screenshots/frame_2150.jpg)

---

# 9. LangSmith tracing (throughout the agent demo)

The instructor opens LangSmith to inspect what happened during execution.

The trace makes it possible to inspect:

- The agent execution.
- The LLM call and its input.
- The tool descriptions/schema supplied to the model.
- The model's tool-call decision and arguments.
- The tool execution and its output.
- The later LLM call and final response.

The outer execution is shown as a LangGraph run. The instructor explains that `create_agent` is powered by LangGraph internally, which is why LangGraph appears in the trace.

**Why tracing is useful:** It turns an apparently magical agent response into inspectable steps. When debugging, check whether the model selected the correct tool, generated sensible arguments, received the expected tool output, and used that output correctly in its final answer.

![LangSmith trace example](screenshots/frame_2300.jpg)

---

# 10. Replacing the static tool with real Tavily search (approx. 38:00–43:00)

The initial function only returns a hard-coded response. The instructor then connects it to the real Tavily search API.

The custom-tool approach is:

1. Import and initialize the Tavily Python client.
2. Read the Tavily API key from the environment.
3. Receive the query argument in the tool function.
4. Call Tavily's search method with that query.
5. Return the search results to the agent.

Conceptual code shape:

```python
from tavily import TavilyClient

tavily_client = TavilyClient()

@tool
def search(query: str) -> str:
    """Search the internet for the given query and return the search result."""
    response = tavily_client.search(query=query)
    return str(response)
```

The key conceptual change is that the tool now returns live search results instead of a fixed string. The agent can use those results to generate a response grounded in the retrieved information.

---

# 11. Multiple tool calls and more detailed searches (approx. 43:00–47:00)

The instructor changes the request to search for three AI-engineer job postings related to LangChain in the Bay Area on LinkedIn.

The trace shows that the model can request **multiple tool calls** in one AI response. The runtime can execute those calls in parallel, and the results are then included in the next LLM call.

The lesson highlights:

- A single user request can lead to multiple search queries.
- Tool calls can include different arguments.
- The model receives the results of the tool calls.
- It then produces a consolidated final answer.

This is more flexible than writing one fixed search query for every user request.

---

# 12. Prefer vendor-provided LangChain tool integrations (approx. 47:00–50:00)

The instructor compares two approaches:

### Approach A — Write a custom wrapper

Write a Python function, call the Tavily SDK yourself, and decorate the function with `@tool`.

**Advantage:** You control the implementation.

**Trade-off:** You are responsible for writing the tool description and defining the arguments correctly. You may not know all the capabilities or options exposed by the vendor SDK.

### Approach B — Use Tavily's LangChain integration

The lesson installs `langchain-tavily` and imports the vendor-provided `TavilySearch` tool. Since this object is already a LangChain tool, it can be passed directly to the agent.

The trace shows additional search arguments, such as domain filtering (the example includes LinkedIn) and search depth. The instructor uses this to demonstrate that the vendor integration can expose richer tool functionality than the simple custom wrapper.

**Best-practice point from the instructor:** When a vendor provides a maintained LangChain integration, consider using it. The vendor may be better positioned to describe its API and expose its capabilities accurately.

The lesson later switches back to the custom implementation for the repository example.

---

# 13. Structured output: why it is needed (approx. 50:00–52:00)

Normally, an LLM returns text. Text is useful for a person to read, but an application may need predictable data that it can parse, serialize, store, or render in a user interface.

**Structured output** means asking the agent to return data that follows a defined schema, such as:

- A JSON object.
- A Pydantic model.
- Another supported typed schema.

The lesson's example is an agent response with:

- `answer`: the agent's answer as a string.
- `sources`: a list of source objects, each containing a URL.

This is useful when an agent's response needs to be consumed by downstream application code rather than displayed only as free-form text.

![Pydantic structured response code](screenshots/frame_2900.jpg)

---

# 14. Defining nested Pydantic models (approx. 52:00–54:00)

The instructor defines two Pydantic models.

## 14.1 Source model

The `Source` model represents a source used by the agent.

- It inherits from `BaseModel`.
- It has a `url` field of type `str`.
- `Field(description=...)` supplies metadata describing the field.

## 14.2 Agent response model

The `AgentResponse` model represents the complete response.

- It inherits from `BaseModel`.
- It has an `answer` field of type `str`.
- It has a `sources` field, which is a list of `Source` objects.
- The `sources` field uses `default_factory=list`, so a new empty list is supplied when no sources are provided.

A cleaned-up equivalent of the structure shown:

```python
from pydantic import BaseModel, Field

class Source(BaseModel):
    """Schema for a source used by the agent."""

    url: str = Field(description="URL of the source")


class AgentResponse(BaseModel):
    """Schema for the agent response with answer and sources."""

    answer: str = Field(description="The agent's answer to the query")
    sources: list[Source] = Field(
        default_factory=list,
        description="List of sources used to generate the answer",
    )
```

### Why use a nested model?

The `sources` field is not just a list of strings in this example. It is a list of typed `Source` objects. This makes the structure explicit and gives each source its own schema.

### Why use `Field` descriptions?

The descriptions explain what each field represents. The instructor notes that this metadata helps the LLM understand what should be placed in each field.

### Why use `default_factory=list`?

It provides a fresh empty list as the default value when sources are not supplied. It avoids using one shared mutable list as a default.

---

# 15. Passing the schema to `create_agent` (approx. 54:00–55:00)

Instead of receiving only a normal text response, the agent is configured with the `response_format` argument.

Conceptually:

```python
agent = create_agent(
    model=model,
    tools=tools,
    response_format=AgentResponse,
)
```

The expected result includes a `structured_response` value that is an instance of the `AgentResponse` Pydantic model.

That object contains:

- The `answer` field.
- The `sources` field.
- A list of `Source` objects, each with a `url`.

The lesson demonstrates inspecting the result in the debugger and in LangSmith. The instructor notes that this makes it straightforward to pass the response into application code, serialize it, return it from a server, and render it in a frontend.

![Structured response in tracing interface](screenshots/frame_3200.jpg)

---

# 16. How structured output works under the hood (approx. 55:00–end)

The lesson introduces two implementation strategies.

## 16.1 Provider strategy

The **provider strategy** uses a model provider's native structured-output capability.

- Some model providers expose a structured-output API.
- The schema can be supplied to that API.
- Supported schema forms discussed include Pydantic models, dataclasses, TypedDict, and JSON Schema.
- The provider/model is responsible for producing output that follows the requested structure.

The lesson says LangChain chooses the provider strategy by default when the model supports native structured output.

## 16.2 Tool strategy

The **tool strategy** is a workaround for models that do not provide a native structured-output API but do support tool calling.

The basic idea described is:

1. LangChain takes the schema supplied by the developer.
2. It represents that schema as a tool.
3. It provides that tool to the LLM.
4. The model is instructed to choose that tool, thereby returning data in the schema's shape.

In this strategy, tool calling is used to make the model produce structured data.

## 16.3 Comparison

| Provider strategy | Tool strategy |
|---|---|
| Uses the model provider's native structured-output API. | Uses the model's tool/function-calling capability. |
| The provider handles structured response generation. | LangChain represents the requested schema as a tool and uses tool calling. |
| Available when the model supports native structured output. | Useful when native structured output is unavailable but tool calling is supported. |

**Main takeaway:** Both strategies aim to return predictable, schema-shaped data. The difference is how the structure is enforced.

![Structured-output strategies in documentation](screenshots/frame_3330.jpg)

---

# 17. End-to-end mental model

Put the concepts together:

```text
User request
    |
    v
Agent runtime sends messages + available tool definitions
    |
    v
LLM reasons about the request
    |
    +---- No tool needed ----------------------+
    |                                         |
    |                                         v
    |                                   Final response
    |
    +---- Tool needed
              |
              v
       LLM returns tool name + arguments
              |
              v
       Agent runtime executes the tool
              |
              v
       Tool returns a ToolMessage/result
              |
              v
       Runtime sends updated conversation to LLM
              |
              +---- Another tool call --> repeat
              |
              +---- Task complete ------> final response
```

When structured output is enabled, the final response is shaped according to the schema instead of being only an unconstrained text string.

## Quick revision

- **Agent:** An LLM-powered system in which the LLM decides what action to take next.
- **Chain:** A workflow whose control flow is defined by the developer.
- **ReAct:** Reasoning + Acting; an iterative reasoning, tool execution, and observation cycle.
- **Tool:** A function/capability made available to the agent.
- **`@tool`:** Converts a Python function into a LangChain tool.
- **Function calling:** Lets the model return a structured request to call a function/tool.
- **Agent runtime:** Executes tool calls and coordinates the loop.
- **`HumanMessage`:** User input.
- **`AIMessage`:** Model output, which may include tool calls.
- **`ToolMessage`:** Tool execution result.
- **LangGraph:** The orchestration/runtime foundation described for modern agents.
- **LangSmith:** Used in the lesson to inspect agent traces and debug execution.
- **Tavily:** Search service used to give the agent web-search capability.
- **Structured output:** A response constrained to a schema.
- **Pydantic `BaseModel`:** Defines typed data models.
- **Pydantic `Field`:** Adds field metadata such as descriptions and defaults.
- **`default_factory=list`:** Creates an empty list default for the `sources` field.
- **Provider strategy:** Uses native model-provider structured output.
- **Tool strategy:** Uses tool calling to produce schema-shaped output.

## Important boundary of this source

The supplied transcript begins a further explanation of how agents run under the hood, but the available material ends shortly after introducing the structured-output provider and tool strategies and beginning the next section. This document therefore covers the concepts and demonstrations present in the supplied transcript; it does not invent the missing continuation.
