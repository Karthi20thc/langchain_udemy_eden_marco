# AI Agents and the ReAct Architecture


## Visual Overview

The infographic below gives a quick visual map of the main ideas in this lesson.

![AI Agents and ReAct architecture overview](images/ai_agents_react_full_overview.png)


## 1. What Is an AI Agent?

An **AI agent** is a software system that uses a Large Language Model (LLM) as a reasoning engine to decide which actions to take and then execute those actions.

The key idea is that an agent does not simply follow a fixed sequence of steps. It can decide what to do next based on the task.

## 2. Agents vs. Chains and Runnables

The main difference is **who controls the workflow**.

| Chains / Runnables | AI Agents |
|---|---|
| The developer defines the control flow in advance. | The LLM dynamically decides what to do next. |
| The sequence of steps is generally hard-coded. | The agent selects the tools or steps needed for the task. |
| An LLM may be used within one or more predefined steps. | The LLM acts as the decision-making component. |

**Example:** In a chain, a developer might define a fixed process: collect text → summarize it → return the summary. In an agent, the LLM can decide whether it needs to search, call an API, or use another tool before responding.

## 3. Giving LLMs Tools

A common way to build an agent is to equip an LLM with **tools**. Tools give the model capabilities beyond generating text.

Examples mentioned in the lesson:

- Make an API call.
- Search for information.
- Read from a database.
- Run code.

Tools are typically functions written by developers before the agent runs. Developers choose which functions to expose, so they control the capabilities available to the agent.

The instructor describes this as giving LLMs additional abilities—or “superpowers”—by connecting them to external actions and services.

## 4. What Is a ReAct Agent?

**ReAct** stands for **Reasoning and Acting**. It is an agent architecture that combines an LLM's ability to reason about a problem with its ability to take actions through tools.

The lesson describes the ReAct process as follows:

1. **Reason:** The LLM thinks through the problem. The instructor connects this stage with chain-of-thought prompting.
2. **Decide:** Based on its reasoning, the LLM determines what action should be taken.
3. **Act:** The agent performs the selected action using an available tool.
4. **Repeat:** The reasoning-and-action process can continue in an iterative loop until the task is complete.

### What are tools in ReAct?

Tools are the abilities made available to the LLM. They can be functions that:

- Make API calls.
- Access a database.
- Execute Python code written by the developer.

Because developers write these functions beforehand, they can decide what capabilities the agent can use.

## 5. ReAct Support in LangChain and LangGraph

The instructor notes that **LangChain and LangGraph provide pre-built ReAct agents** that developers can create and customize.

These agents can:

- Invoke tools.
- Handle complex workflows.
- Maintain state during long-running tasks.

## 6. What Comes Next in the Course?

This lesson is a conceptual introduction. It does not include implementation code or a live demonstration.

The upcoming section will build a **search agent using LangChain and the ReAct architecture**. Its immediate goal is to teach the interface for equipping an LLM with tools.

A later section will examine how the agent is implemented internally, so learners can understand how it works under the hood.

## Quick Revision

| Term | Meaning |
|---|---|
| **AI agent** | A software system that uses an LLM to decide and execute actions. |
| **LLM** | The reasoning engine used by the agent to decide what to do. |
| **Chain / runnable** | A workflow whose sequence of steps is defined by the developer. |
| **Tool** | A function or capability made available to an LLM. |
| **ReAct** | An architecture combining Reasoning and Acting. |
| **Reasoning** | The LLM's process of considering the problem and choosing an action. |
| **Acting** | Carrying out the chosen action, typically through a tool. |
| **Iterative loop** | Repeating reasoning and action until the task is complete. |

## Key Takeaways

1. An AI agent uses an LLM as a reasoning engine to decide which actions to take.
2. In a conventional chain, the developer defines the control flow; in an agent, the LLM decides what to do next.
3. Tools connect an LLM to capabilities such as APIs, search, databases, and code execution.
4. ReAct means **Reasoning and Acting**: the LLM reasons, chooses an action, uses a tool, and repeats as needed.
5. LangChain and LangGraph offer pre-built ReAct agents that can be customized.
6. The next practical lesson will build a search agent and demonstrate how to equip an LLM with tools.

---
*Notes summarized from the tutorial transcript provided. The summary follows the concepts and examples covered in the lesson.*

## Detailed Analogy Infographic

Use this second infographic as a topic-by-topic visual reference. It includes analogies and diagrams for agents, chains, tools, ReAct, the iterative workflow, and the upcoming search-agent example.

![AI Agents and ReAct topic-by-topic infographic](images/ai_agents_react_topic_infographic.png)
