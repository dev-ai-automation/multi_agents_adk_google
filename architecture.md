# Multi-Agent System Architecture

## Layered Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (FastAPI)                      │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ REST Endpoints:                                      │    │
│  │ - /agents/{dept}/query (POST)                        │    │
│  │ - /agents/{dept}/manager/task (POST)                 │    │
│  │ - /agents/{dept}/employee/{id}/task (POST)           │    │
│  │ - /metrics/monitoring (GET)                          │    │
│  │ - /metrics/performance (GET)                         │    │
│  │ - /metrics/security (GET)                            │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│                 Agent Layer (Google ADK)                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ Agent Orchestrator:                                  │    │
│  │ - Manages agent lifecycle                            │    │
│  │ - Routes tasks to departments                        │    │
│  │ - Coordinates between agents                         │    │
│  │                                                     │    │
│  │ Department Agents:                                   │    │
│  │ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐     │    │
│  │ │ Sales       │ │ Customer    │ │ Billing     │     │    │
│  │ │ - Manager   │ │ Service     │ │ - Manager   │     │    │
│  │ │ - Emp1      │ │ - Manager   │ │ - Emp1      │     │    │
│  │ │ - Emp2      │ │ - Emp1      │ │ - Emp2      │     │    │
│  │ └─────────────┘ │ - Emp2      │ └─────────────┘     │    │
│  │                 └─────────────┘                     │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│              Business Logic Layer                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ Agent Behaviors:                                     │    │
│  │ - Task processing logic                              │    │
│  │ - Department-specific workflows                      │    │
│  │ - Manager coordination                               │    │
│  │ - Employee specialization                            │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────┐
│              Infrastructure Layer                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ OpenAI Integration:                                 │    │
│  │ - Chat completions for agent responses              │    │
│  │ - API key management                                │    │
│  │                                                     │    │
│  │ Metrics Collection:                                 │    │
│  │ - Prometheus for monitoring                         │    │
│  │ - Performance metrics (response times, throughput) │    │
│  │ - Security metrics (access logs, auth)              │    │
│  │                                                     │    │
│  │ Configuration:                                      │    │
│  │ - Environment variables                             │    │
│  │ - API keys, settings                                │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

1. **Request** → API Layer receives REST request
2. **Routing** → Agent Layer routes to appropriate department
3. **Processing** → Business Logic executes agent behaviors
4. **LLM Call** → Infrastructure calls OpenAI API for responses
5. **Metrics** → Infrastructure collects and exposes metrics
6. **Response** → API Layer returns result to client

## Agent Hierarchy

- **Manager**: Coordinates department tasks, delegates to employees
- **Employee 1**: Specialized in specific tasks (e.g., Sales: lead generation)
- **Employee 2**: Specialized in other tasks (e.g., Sales: closing deals)

Each agent uses OpenAI for intelligent responses based on their role.