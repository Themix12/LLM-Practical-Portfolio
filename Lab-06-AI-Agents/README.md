# Lab 06 - Building a Tool-Using AI Agent with Ollama

## Laboratory Session

Lab 06 - Building a Tool-Using AI Agent with Ollama

## Objective

The aim of this lab was to understand how AI agents use external tools, memory, knowledge retrieval and workflow automation to perform practical tasks.

## Tools and Technologies

- Python
- Visual Studio Code
- macOS
- Ollama
- Llama 3.2
- LangChain
- SQLite
- ChromaDB
- Flask
- Docker
- n8n
- Google Calendar API
- Google Sheets
- Google Docs
- Gmail
- Google OAuth

## Tasks and Implementation

### Part A - Building a Calculator Agent

I created an AI agent using Ollama and LangChain. The agent was connected to a calculator tool to perform mathematical calculations based on user requests.

### Exercise - Multiple Tools

I extended the AI agent by adding the following tools:

- Calculator
- Date and time
- TextEdit
- File search
- File creation
- System information

Since I used macOS, TextEdit was used instead of Windows Notepad.

### Part B - AI Agent Memory

I implemented an AI agent with memory using SQLite. The agent was designed to store and retrieve user information and maintain conversation context.

### Part C - RAG-Powered AI Agent

I integrated Retrieval-Augmented Generation (RAG) into the AI agent using a university knowledge base.

The agent included three main tools:

- Calculator tool
- Memory search tool
- University knowledge search tool

### Part D - Google Calendar Integration

I configured Google OAuth and the Google Calendar API to allow the agent to check calendar schedules and create events.

### Part E - n8n Workflow Automation

I installed and configured Docker to run n8n locally. I connected the AI agent to a local Ollama model and configured memory and external tools.

The workflow was configured using the Asia/Colombo time zone.

### Final Exercise - Intelligent University Assistant

I developed an AI agent workflow to assist with university administrative tasks.

The workflow included the following features:

- Chat-based user interaction
- Local LLM integration
- Conversation memory
- Google Calendar integration
- Human approval before event creation
- Google Sheets integration
- Google Docs integration
- Gmail notifications
- RAG-based university information retrieval through a Flask API

## Results and Evidence

The calculator and multiple-tool agents were tested using different user requests.

SQLite memory and RAG-based information retrieval were implemented and tested.

The n8n workflow was connected to the local language model and Google services. Human approval was tested for calendar event creation.

Gmail notifications and RAG information retrieval were also tested. Google Docs integration was implemented, although the generated document content still required improvements.

The final workflow demonstrated how different tools and services could be combined into a university assistant.

### Supporting Evidence

- [Python Source Code and Workflow Files](notebooks/)
- [Practical Screenshots](screenshots/)

## Observations

I observed that AI agents can perform more useful tasks when connected to external tools and services.

Memory helped the agent maintain conversation context, while RAG allowed it to retrieve information from a university knowledge base.

Human approval provided an additional safety step before performing calendar actions.

Some configurations required troubleshooting because I used macOS instead of Windows.

I also observed that AI-generated responses and documents require verification because the model can produce incorrect or incomplete information.

Authentication credentials and access tokens are not included in this public repository for security reasons.

## Learning Outcomes

From this lab, I learned how to:

- Build AI agents using Ollama and LangChain.
- Connect multiple tools to an AI agent.
- Implement persistent memory using SQLite.
- Integrate RAG into an AI agent.
- Configure Google OAuth and external APIs.
- Run n8n locally using Docker.
- Build AI-powered automation workflows.
- Implement human approval for automated actions.
- Integrate Google Calendar, Google Sheets, Google Docs and Gmail.
- Develop a practical intelligent university assistant.
- Identify limitations and security considerations in AI agents.
