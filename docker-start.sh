#!/bin/bash

# Multi-Agent System Docker Startup Script
# This script helps you get started with the Docker deployment

set -e

echo "🚀 Multi-Agent System Docker Setup"
echo "=================================="

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✅ .env file created. Please edit it with your API keys."
        echo ""
        echo "⚠️  IMPORTANT: You need to set your OPENAI_API_KEY in the .env file"
        echo "   Edit .env file now and then re-run this script."
        exit 1
    else
        echo "❌ .env.example file not found. Please create .env manually."
        exit 1
    fi
fi

# Check if OPENAI_API_KEY is set
if ! grep -q "OPENAI_API_KEY=your_openai_api_key_here" .env; then
    echo "✅ OPENAI_API_KEY appears to be configured."
else
    echo "⚠️  Please set your OPENAI_API_KEY in the .env file."
    exit 1
fi

echo "🔨 Building Docker images..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

echo ""
echo "✅ Multi-Agent System is starting up!"
echo ""
echo "📊 Service URLs:"
echo "   • API: http://localhost:8000"
echo "   • API Docs: http://localhost:8000/docs"
echo "   • Health Check: http://localhost:8000/metrics/monitoring"
echo ""
echo "🔍 To view logs: docker-compose logs -f"
echo "🛑 To stop: docker-compose down"
echo ""
echo "⏳ Waiting for services to be ready..."
sleep 10

# Health check
if curl -f http://localhost:8000/metrics/monitoring &>/dev/null; then
    echo "✅ API is healthy and ready!"
else
    echo "⚠️  API is still starting up. Check logs with: docker-compose logs -f multi-agent-api"
fi

echo ""
echo "🎉 Setup complete! Your Multi-Agent System is running."