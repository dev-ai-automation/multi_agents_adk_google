# Multi-Agent System Makefile
.PHONY: help build up down restart logs clean test lint format

# Default target
help: ## Show this help message
	@echo "Multi-Agent System Docker Commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Development commands
build: ## Build the Docker images
	docker-compose build --no-cache

up: ## Start all services
	docker-compose up -d

up-build: ## Build and start all services
	docker-compose up --build -d

up-monitoring: ## Start with monitoring stack (Prometheus + Grafana)
	docker-compose --profile monitoring up -d

down: ## Stop all services
	docker-compose down

restart: ## Restart all services
	docker-compose restart

logs: ## Show logs from all services
	docker-compose logs -f

logs-api: ## Show logs from API service only
	docker-compose logs -f multi-agent-api

# Monitoring commands
monitoring-up: ## Start monitoring stack
	docker-compose --profile monitoring up -d prometheus grafana

monitoring-down: ## Stop monitoring stack
	docker-compose --profile monitoring down

# Cleanup commands
clean: ## Remove all containers, volumes, and images
	docker-compose down -v --rmi all

clean-volumes: ## Remove all volumes
	docker-compose down -v

# Testing commands
test: ## Run tests inside container
	docker-compose exec multi-agent-api python -m pytest tests/ -v

test-local: ## Run tests locally
	python -m pytest tests/ -v

# Code quality commands
lint: ## Run linting
	docker-compose exec multi-agent-api python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	docker-compose exec multi-agent-api python -m flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics

format: ## Format code with black
	docker-compose exec multi-agent-api python -m black . --line-length 127

# Health check
health: ## Check service health
	docker-compose ps
	@echo ""
	@echo "API Health Check:"
	@curl -f http://localhost:8000/metrics/monitoring || echo "API is not healthy"

# Database commands (if using database)
# db-shell: ## Access database shell
# 	docker-compose exec postgres psql -U devuser -d multiagent_dev

# Redis commands (if using Redis)
# redis-shell: ## Access Redis shell
# 	docker-compose exec redis redis-cli

# Production deployment
deploy: ## Deploy to production (example)
	@echo "Deploying to production..."
	# Add your deployment commands here
	# docker-compose -f docker-compose.prod.yml up -d

# Development setup
dev-setup: ## Setup development environment
	cp .env.example .env
	@echo "Please edit .env file with your API keys"
	@echo "Then run: make build && make up"

# Security scan
security-scan: ## Run security scan on Docker image
	docker-compose build
	docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
		security-tools/trivy:latest image multi-agent-system:latest

# Backup
backup: ## Create backup of volumes and configuration
	@echo "Creating backup..."
	mkdir -p backups
	docker run --rm -v $(pwd):/backup alpine tar czf /backup/backup-$(shell date +%Y%m%d-%H%M%S).tar.gz \
		/app/logs /app/monitoring