# Multi-Agent News Pipeline (CLI)

## 📋 Overview

This project demonstrates an **enterprise-grade Agentic AI system** using a modular, multi-agent architecture to autonomously generate professional news articles. The system decomposes complex news generation tasks into specialized agents that work together in a coordinated pipeline.

### Key Features

- ✅ **Task Decomposition** – Complex tasks broken into specialized agent roles
- ✅ **Multi-Agent Orchestration** – Agents execute in sequence: Research → Summarize → Report
- ✅ **Azure OpenAI Integration** – Leverages cutting-edge LLM capabilities
- ✅ **Enterprise Architecture** – Clean, modular, and scalable design
- ✅ **Centralized Logging** – Full execution tracing and debugging
- ✅ **Environment Configuration** – Secure credential management
- ✅ **CLI Interface** – User-friendly command-line interaction

---

## 🎯 Project Purpose

The system automates the generation of high-quality news articles by:

1. **Research Agent** – Gathers comprehensive, factual information on a topic
2. **Summarizer Agent** – Distills key insights from research output
3. **Reporter Agent** – Crafts a professional, well-structured news article

This demonstrates how agentic AI can handle complex, multi-step workflows with autonomous, specialized components.

---

## 📁 Complete File & Folder Structure

### **Root Level Files**

#### `main.py`

**Purpose:** Primary CLI entry point for the application  
**Responsibility:**

- Accepts user input (news topic)
- Instantiates and runs the `NewsPipeline`
- Displays execution timeline and final output
- Formats console output with visual separators

**Key Functions:**

- `main()` – Orchestrates user interaction and pipeline execution

**Usage:**

```bash
python main.py
```

---

#### `.env`

**Purpose:** Environment configuration and sensitive credentials  
**Contains:**

- `AZURE_OPENAI_ENDPOINT` – Azure OpenAI service endpoint URL
- `AZURE_OPENAI_KEY` – API authentication key
- `AZURE_OPENAI_DEPLOYMENT` – Model deployment name
- `AZURE_OPENAI_API_VERSION` – API version specification

**Security Note:** Store this file securely and never commit to version control.

---

#### `requirements.txt`

**Purpose:** Python dependencies specification  
**Contains:** All required packages and versions needed for:

- Azure OpenAI SDK
- HTTP requests
- Environment variable management
- Logging and utilities

**Installation:**

```bash
pip install -r requirements.txt
```

---

#### `README.md`

**Purpose:** Project documentation  
**Contains:**

- Architecture overview
- File descriptions
- Setup and usage instructions
- Design principles

---

### **`agents/` Folder** – Autonomous Agent Implementations

Core business logic layer containing all specialized AI agents.

#### `agents/__init__.py`

**Purpose:** Python package initialization  
**Exports:** Agent classes for import

---

#### `agents/base_agent.py`

**Purpose:** Abstract base class for all agents  
**Responsibility:**

- Defines common agent interface
- Handles LLM communication
- Implements logging and execution tracing
- Manages performance metrics

**Key Classes:**

- `BaseAgent` – Abstract parent class

**Key Methods:**

- `__init__(role, responsibility)` – Initialize agent with role and responsibility
- `run(input_data: str) -> str` – Execute agent task (implemented by subclasses)
- `_execute(system_prompt, user_prompt) -> str` – Internal method for LLM calls with timing

**Features:**

- Automatic logging of execution start/completion
- Execution time tracking
- Exception handling with error logging
- Access to shared LLM service and logger

---

#### `agents/research_agent.py`

**Purpose:** Gathers comprehensive, verified information on a topic  
**Responsibility:**

- Conducts in-depth research on given topics
- Ensures factual accuracy
- Provides structured research output

**Key Classes:**

- `ResearchAgent` – Extends `BaseAgent`

**Key Methods:**

- `run(topic: str) -> str` – Conducts research and returns findings

**System Prompt Focus:**

- Acts as expert researcher
- Emphasizes factual verification
- Requires citing sources
- Prioritizes accuracy over brevity

---

#### `agents/summarizer_agent.py`

**Purpose:** Condenses research output into key insights  
**Responsibility:**

- Distills lengthy research into concise summaries
- Removes redundancy and noise
- Extracts critical information
- Maintains context

**Key Classes:**

- `SummarizerAgent` – Extends `BaseAgent`

**Key Methods:**

- `run(research_output: str) -> str` – Summarizes research and returns condensed version

**System Prompt Focus:**

- Acts as skilled summarizer
- Focuses on key points
- Maintains clarity and coherence
- Preserves important context

---

#### `agents/reporter_agent.py`

**Purpose:** Generates professional, publishable news articles  
**Responsibility:**

- Transforms summarized information into news format
- Applies journalistic standards
- Creates engaging headlines and structure
- Formats for publication

**Key Classes:**

- `ReporterAgent` – Extends `BaseAgent`

**Key Methods:**

- `run(summary: str) -> str` – Creates news article from summary

**System Prompt Focus:**

- Acts as professional journalist
- Applies journalistic best practices
- Creates compelling narratives
- Structures article (headline, intro, body, conclusion)

---

### **`pipeline/` Folder** – Workflow Orchestration

Manages the execution flow and coordination of agents.

#### `pipeline/__init__.py`

**Purpose:** Python package initialization  
**Exports:** Pipeline classes

---

#### `pipeline/news_pipeline.py`

**Purpose:** Orchestrates the complete multi-agent workflow  
**Responsibility:**

- Manages agent sequencing
- Passes output from one agent to the next
- Coordinates the Research → Summarize → Report flow
- Provides logging checkpoints

**Key Classes:**

- `NewsPipeline` – Main orchestrator

**Key Methods:**

- `run(topic: str) -> str` – Executes full pipeline and returns final article

**Pipeline Flow:**

1. Research Agent processes topic → research findings
2. Summarizer Agent processes findings → condensed summary
3. Reporter Agent processes summary → final news article

**Benefit:**

- Clear separation of concerns
- Easy to modify or extend workflow
- Agents remain loosely coupled
- Testable pipeline logic

---

### **`services/` Folder** – External Service Integrations

Abstracts external service dependencies.

#### `services/__init__.py`

**Purpose:** Python package initialization  
**Exports:** Service classes

---

#### `services/azure_openai_service.py`

**Purpose:** Centralized Azure OpenAI integration layer  
**Responsibility:**

- Manages Azure OpenAI client initialization
- Handles API authentication
- Executes LLM API calls
- Manages error handling and retries
- Provides unified interface for LLM operations

**Key Classes:**

- `AzureOpenAIService` – Azure OpenAI wrapper

**Key Methods:**

- `generate(system_prompt, user_prompt) -> str` – Calls LLM and returns response

**Configuration:**

- Reads credentials from `config/settings.py`
- Supports model deployment configuration
- Handles API versioning

**Benefit:**

- Single point of LLM integration
- Easy to swap LLM providers (switch to OpenAI, Anthropic, etc.)
- Centralized error handling
- Simplified testing and mocking

---

### **`config/` Folder** – Application Configuration

Centralized settings and environment management.

#### `config/__init__.py`

**Purpose:** Python package initialization

---

#### `config/settings.py`

**Purpose:** Configuration loader and centralized settings  
**Responsibility:**

- Loads environment variables from `.env`
- Provides configuration constants
- Validates required settings
- Supports multi-environment setup

**Key Variables:**

- `AZURE_OPENAI_ENDPOINT` – Service endpoint
- `AZURE_OPENAI_KEY` – Authentication key
- `AZURE_OPENAI_DEPLOYMENT` – Model deployment
- `AZURE_OPENAI_API_VERSION` – API version

**Best Practices:**

- Single source of truth for configuration
- Environment-based overrides (dev, test, prod)
- Validated on startup
- No hardcoded secrets

---

### **`utils/` Folder** – Shared Utilities

Reusable components across the application.

#### `utils/__init__.py`

**Purpose:** Python package initialization

---

#### `utils/logger.py`

**Purpose:** Centralized logging and execution tracing utility  
**Responsibility:**

- Provides consistent logging format
- Tracks agent execution lifecycle
- Enables debugging and monitoring
- Timestamp all events

**Key Functions:**

- `get_logger(agent_name: str)` – Returns configured logger for agent

**Logging Levels:**

- `INFO` – Execution start/completion, major milestones
- `ERROR` – Failures and exceptions
- `DEBUG` – Detailed execution flow (optional)

**Benefits:**

- Unified logging format across all agents
- Easy monitoring and debugging
- Execution traceability
- Performance metrics capture

---

## 🏗️ Architecture Principles

| Principle                         | Implementation                                                   |
| --------------------------------- | ---------------------------------------------------------------- |
| **Single Responsibility**         | Each agent has one task; each module has clear purpose           |
| **Dependency Inversion**          | Agents depend on abstract services, not concrete implementations |
| **Separation of Concerns**        | UI (main.py) separate from business logic (agents/pipeline)      |
| **Configuration Externalization** | Settings in `.env` and `config/`, not hardcoded                  |
| **Logging & Observability**       | Centralized logger provides execution traceability               |
| **Modularity**                    | New agents can be added without modifying existing code          |
| **Testability**                   | Clear interfaces make unit testing straightforward               |

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8+
- Azure OpenAI account with API access
- Environment variables configured

### Installation

```bash
# Clone or download project
cd multi_agent_news_pipeline

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Azure credentials
```

### Running the Application

```bash
python main.py
```

Enter a news topic when prompted, and the system will:

1. Research the topic in depth
2. Summarize findings
3. Generate a professional news article

---

## 📊 Execution Flow Diagram

```
┌─────────────────────────────────────┐
│         User Input (Topic)          │
│         (main.py)                   │
└────────────────┬────────────────────┘
                 │
┌────────────────▼────────────────────┐
│      NewsPipeline.run()             │
│      (pipeline/news_pipeline.py)    │
└────────────────┬────────────────────┘
                 │
     ┌───────────┴───────────┬──────────────┐
     │                       │              │
┌────▼──────────────┐  ┌─────▼───────┐  ┌──▼─────────────┐
│ Research Agent    │  │ Summarizer  │  │ Reporter Agent │
│ (research_..py)   │  │ Agent       │  │ (reporter_..)  │
│                   │  │ (summarizer)│  │                │
│ Topic → Research  │  │ Research →  │  │ Summary →      │
│ Findings          │  │ Summary     │  │ News Article   │
└────┬──────────────┘  └─────┬───────┘  └──┬─────────────┘
     │                       │              │
     │ (BaseAgent._execute)  │              │
     └───────────┬───────────┴──────────────┘
                 │
         ┌───────▼──────────┐
         │ AzureOpenAI      │
         │ Service          │
         │ LLM Calls        │
         └──────────────────┘
                 │
     ┌───────────▼───────────┐
     │  Final News Article   │
     │  (Console Output)     │
     └───────────────────────┘
```

---

## 🔑 Key Design Decisions

1. **Agent Base Class:** Code reuse, consistent logging, unified LLM access
2. **Pipeline Orchestrator:** Loose coupling between agents, easy workflow modification
3. **Service Layer:** Abstraction enables easy LLM provider switching
4. **Centralized Config:** Multi-environment support without code changes
5. **Dedicated Logger:** Consistent tracing across all agents

---

## 📚 Extension Points

### Add New Agent

1. Create `new_agent.py` in `agents/` folder
2. Inherit from `BaseAgent`
3. Implement `run(input_data: str) -> str` method
4. Integrate into pipeline workflow

### Switch LLM Provider

1. Modify `services/azure_openai_service.py`
2. Change client initialization and API calls
3. Update `config/settings.py` with new provider credentials
4. Agents remain unchanged

### Modify Pipeline

1. Edit `pipeline/news_pipeline.py`
2. Reorder agents or add new ones
3. Change data flow between agents
4. No changes needed to agents

---

## 🤝 Contributing

Follow the established architectural patterns:

- Keep agents focused on single responsibility
- Use centralized logging
- Store configuration in `config/settings.py`
- Integrate external services through `services/` layer
- Update this README with new components

---

## 📝 License & Notes

This project demonstrates enterprise agentic AI patterns suitable for:

- System design interviews
- Production-grade AI applications
- Team collaboration projects
- Educational purposes
