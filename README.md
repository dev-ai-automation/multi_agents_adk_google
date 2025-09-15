# Multi-Agent System with Google ADK

A layered Multi-Agent system built with Google Agent Development Kit (ADK), OpenAI integration, and FastAPI for REST API consumption.

## Architecture

The system follows a layered architecture:

- **API Layer**: FastAPI REST endpoints for agent interactions and metrics
- **Agent Layer**: Google ADK for agent orchestration and management
- **Business Logic Layer**: Department-specific agent behaviors
- **Infrastructure Layer**: OpenAI API integration and metrics collection

## Departments & Agents

### Sales Department
- **Sales Manager**: Oversees sales operations and coordinates team
- **Lead Generation Specialist**: Finds and qualifies potential customers
- **Closing Specialist**: Handles deal negotiation and closing

### Customer Service Department
- **Customer Service Manager**: Manages support operations
- **Technical Support Specialist**: Provides technical assistance
- **Account Management Specialist**: Handles account inquiries

### Billing Department
- **Billing Manager**: Oversees billing operations
- **Invoice Processing Specialist**: Creates and processes invoices
- **Collections Specialist**: Handles overdue accounts

## Setup

### Option 1: Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd multi_agents_adk_google
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   - Copy `.env.example` to `.env` and update with your API keys:
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

4. **Run the application**
   ```bash
   python api/main.py
   ```

   The API will be available at `http://localhost:8000`

### Option 2: Docker Deployment

1. **Prerequisites**
   - Docker and Docker Compose installed
   - OpenAI API key

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key
   ```

3. **Build and run with Docker Compose**
   ```bash
   # Build and start the application
   docker-compose up --build

   # Or run in background
   docker-compose up -d --build
   ```

4. **Access the application**
   - API: `http://localhost:8000`
   - Prometheus (optional): `http://localhost:9090`
   - Grafana (optional): `http://localhost:3000` (admin/admin)

5. **Stop the application**
   ```bash
   docker-compose down
   ```

### Option 3: Docker with Monitoring Stack

To run with full monitoring (Prometheus + Grafana):

```bash
# Start with monitoring
docker-compose --profile monitoring up -d

# Access monitoring
# - Grafana: http://localhost:3000 (admin/admin)
# - Prometheus: http://localhost:9090
```

### Docker Security Features

- **Non-root user**: Application runs as non-privileged user
- **Minimal base image**: Uses Python slim for smaller attack surface
- **No secrets in image**: Environment variables for sensitive data
- **Resource limits**: CPU and memory constraints
- **Read-only filesystem**: Prevents unauthorized modifications
- **Health checks**: Automatic container health monitoring

## API Endpoints

### Agent Interactions

- `POST /agents/{department}/query` - Auto-route task to appropriate agent
- `POST /agents/{department}/manager/task` - Send task to department manager
- `POST /agents/{department}/employee/{type}/task` - Send task to specific employee

### Metrics

- `GET /metrics/monitoring` - System monitoring metrics
- `GET /metrics/performance` - Performance metrics
- `GET /metrics/security` - Security metrics
- `GET /metrics/prometheus` - Prometheus format metrics

### Management

- `GET /agents/{department}/status` - Department agent status
- `GET /agents/status` - All agents status
- `POST /agents/reset-metrics` - Reset all metrics

## Usage Examples

### Query Sales Department
```bash
curl -X POST "http://localhost:8000/agents/sales/query" \
  -H "Content-Type: application/json" \
  -d '{"task": "Find potential customers for our new product"}'
```

### Get Performance Metrics
```bash
curl -X GET "http://localhost:8000/metrics/performance"
```

### Send Task to Specific Employee
```bash
curl -X POST "http://localhost:8000/agents/customer_service/employee/technical_support/task" \
  -H "Content-Type: application/json" \
  -d '{"task": "Help customer troubleshoot login issues"}'
```

## Configuration

Environment variables in `.env`:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `GOOGLE_CLOUD_PROJECT`: Google Cloud project ID (optional)
- `API_HOST`: API host (default: 0.0.0.0)
- `API_PORT`: API port (default: 8000)
- `LOG_LEVEL`: Logging level (default: INFO)

## Testing

Run tests with:
```bash
python -m pytest tests/
```

## Docker Best Practices Implemented

### Security
- **Non-root execution**: Application runs as unprivileged user
- **Minimal attack surface**: Uses slim base image with only essential packages
- **No embedded secrets**: All sensitive data via environment variables
- **Read-only filesystem**: Prevents runtime file modifications
- **Resource constraints**: CPU and memory limits prevent resource exhaustion
- **Health checks**: Automatic monitoring of container health

### Performance
- **Multi-stage builds**: Separate build and runtime stages for smaller images
- **Layer caching**: Optimized Dockerfile for efficient rebuilds
- **Virtual environment**: Isolated Python environment
- **Dependency optimization**: Cached pip installs in build stage
- **Resource limits**: Prevents resource contention

### Monitoring & Observability
- **Prometheus integration**: Industry-standard metrics collection
- **Grafana dashboards**: Visual monitoring interface
- **Health endpoints**: Application health monitoring
- **Structured logging**: JSON-formatted logs for better parsing
- **Metrics export**: Prometheus-compatible metrics endpoint

## Features

- **Layered Architecture**: Clean separation of concerns
- **Auto-routing**: Intelligent task routing to appropriate agents
- **Metrics Collection**: Comprehensive monitoring, performance, and security metrics
- **OpenAI Integration**: LLM-powered agent responses
- **Google ADK**: Agent management and orchestration
- **REST API**: Easy integration with external systems
- **Prometheus Metrics**: Industry-standard metrics format
- **Docker Containerization**: Production-ready containerization
- **Security Hardening**: Non-root execution and minimal privileges
- **Monitoring Stack**: Optional Prometheus + Grafana setup

## Security

- API key authentication for OpenAI
- Metrics collection for security events
- Input validation and error handling
- Logging for audit trails

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Docker Files Overview

The following Docker-related files have been created for easy deployment:

### Core Files
- **`Dockerfile`**: Multi-stage build with security best practices
- **`docker-compose.yml`**: Production deployment configuration
- **`docker-compose.override.yml`**: Development overrides (optional)
- **`.dockerignore`**: Excludes unnecessary files from build context

### Monitoring & Observability
- **`monitoring/prometheus.yml`**: Prometheus configuration
- **`monitoring/grafana/provisioning/datasources/prometheus.yml`**: Grafana datasource config
- **`monitoring/grafana/provisioning/dashboards/dashboard.yml`**: Dashboard provisioning
- **`monitoring/grafana/provisioning/dashboards/multi-agent-dashboard.json`**: Sample dashboard

### Utilities
- **`Makefile`**: Common Docker operations (build, deploy, logs, etc.)
- **`docker-start.sh`**: Quick start script for first-time setup
- **`.env.example`**: Environment variables template

### Quick Start Commands

Using Make (recommended):
```bash
make build          # Build images
make up            # Start services
make logs          # View logs
make health        # Check health
make down          # Stop services
```

Using Docker Compose directly:
```bash
docker-compose up --build -d                    # Start application
docker-compose --profile monitoring up -d      # Start with monitoring
docker-compose logs -f                         # View logs
docker-compose down                            # Stop services
```

Using the startup script:
```bash
./docker-start.sh   # Automated setup and startup
```

## License

This project is licensed under the MIT License.