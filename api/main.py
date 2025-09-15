from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional, Union
import logging
import time
from core.orchestrator import AgentOrchestrator
from metrics.collector import metrics_collector
from config import config

# Configure logging
logging.basicConfig(level=getattr(logging, config.LOG_LEVEL))
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Multi-Agent System API",
    description="REST API for interacting with specialized AI agents",
    version="1.0.0"
)

# Initialize orchestrator
orchestrator = AgentOrchestrator()

# Pydantic models
class TaskRequest(BaseModel):
    task: str
    context: Optional[Dict[str, Any]] = None

class AgentResponse(BaseModel):
    agent: Union[str, Dict[str, Any]]
    department: str
    agent_type: str
    response: str
    action: str
    metrics: Optional[Dict[str, Any]] = None

# Dependency to get orchestrator
def get_orchestrator():
    return orchestrator

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Multi-Agent System API",
        "departments": list(orchestrator.departments.keys()),
        "endpoints": [
            "/agents/{department}/query",
            "/agents/{department}/manager/task",
            "/agents/{department}/employee/{type}/task",
            "/metrics/monitoring",
            "/metrics/performance",
            "/metrics/security"
        ]
    }

@app.post("/agents/{department}/query", response_model=AgentResponse)
async def query_department(
    department: str,
    request: TaskRequest,
    orch: AgentOrchestrator = Depends(get_orchestrator)
):
    """Query any agent in a department (auto-routing)"""
    start_time = time.time()
    agent_type = "unknown"
    status = "success"

    try:
        result = orch.route_task(department, request.task, request.context)
        if "error" in result:
            status = "error"
            raise HTTPException(status_code=400, detail=result["error"])

        agent_type = result.get("agent_type", "unknown")

        # Record metrics
        duration = time.time() - start_time
        metrics_collector.record_request(department, agent_type, status)
        metrics_collector.record_response_time(department, agent_type, duration)

        # Handle agent field - could be string or dict
        agent_data = result.get("agent", "Unknown")
        if isinstance(agent_data, dict):
            agent_name = agent_data.get("name", "Unknown")
            agent_metrics = agent_data.get("metrics")
        else:
            agent_name = agent_data
            agent_metrics = None

        return AgentResponse(
            agent=agent_name,
            department=department,
            agent_type=agent_type,
            response=result.get("response", ""),
            action=result.get("action", "processed"),
            metrics=agent_metrics
        )
    except HTTPException:
        raise
    except Exception as e:
        status = "error"
        duration = time.time() - start_time
        metrics_collector.record_request(department, agent_type, status)
        metrics_collector.record_response_time(department, agent_type, duration)
        metrics_collector.record_error(department, agent_type, "internal_error")

        logger.error(f"Error in query_department: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/agents/{department}/manager/task", response_model=AgentResponse)
async def manager_task(
    department: str,
    request: TaskRequest,
    orch: AgentOrchestrator = Depends(get_orchestrator)
):
    """Send task directly to department manager"""
    try:
        manager = orch.get_agent(department, "manager")
        if not manager:
            raise HTTPException(status_code=404, detail=f"Manager not found for department {department}")

        result = manager.process_task(request.task, request.context)
        result["department"] = department
        result["agent_type"] = "manager"

        # Handle agent field - could be string or dict
        agent_data = result.get("agent", manager.name)
        if isinstance(agent_data, dict):
            agent_name = agent_data.get("name", manager.name)
            agent_metrics = agent_data.get("metrics")
        else:
            agent_name = agent_data
            agent_metrics = None

        return AgentResponse(
            agent=agent_name,
            department=department,
            agent_type="manager",
            response=result.get("response", ""),
            action=result.get("action", "processed"),
            metrics=agent_metrics
        )
    except Exception as e:
        logger.error(f"Error in manager_task: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/agents/{department}/employee/{employee_type}/task", response_model=AgentResponse)
async def employee_task(
    department: str,
    employee_type: str,
    request: TaskRequest,
    orch: AgentOrchestrator = Depends(get_orchestrator)
):
    """Send task directly to specific employee type"""
    try:
        employee = orch.get_agent(department, "employee", employee_type)
        if not employee:
            raise HTTPException(
                status_code=404,
                detail=f"Employee type '{employee_type}' not found in department {department}"
            )

        result = employee.process_task(request.task, request.context)
        result["department"] = department
        result["agent_type"] = employee_type

        # Handle agent field - could be string or dict
        agent_data = result.get("agent", employee.name)
        if isinstance(agent_data, dict):
            agent_name = agent_data.get("name", employee.name)
            agent_metrics = agent_data.get("metrics")
        else:
            agent_name = agent_data
            agent_metrics = None

        return AgentResponse(
            agent=agent_name,
            department=department,
            agent_type=employee_type,
            response=result.get("response", ""),
            action=result.get("action", "processed"),
            metrics=agent_metrics
        )
    except Exception as e:
        logger.error(f"Error in employee_task: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents/{department}/status")
async def department_status(
    department: str,
    orch: AgentOrchestrator = Depends(get_orchestrator)
):
    """Get status of all agents in a department"""
    try:
        status = orch.get_department_agents(department)
        if "error" in status:
            raise HTTPException(status_code=404, detail=status["error"])
        return status
    except Exception as e:
        logger.error(f"Error in department_status: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents/status")
async def all_agents_status(orch: AgentOrchestrator = Depends(get_orchestrator)):
    """Get status of all agents in the system"""
    try:
        return orch.get_all_agents_status()
    except Exception as e:
        logger.error(f"Error in all_agents_status: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/agents/reset-metrics")
async def reset_metrics(orch: AgentOrchestrator = Depends(get_orchestrator)):
    """Reset metrics for all agents"""
    try:
        orch.reset_all_metrics()
        metrics_collector.reset_metrics()
        return {"message": "All agent and system metrics have been reset"}
    except Exception as e:
        logger.error(f"Error in reset_metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics/monitoring")
async def monitoring_metrics():
    """Get monitoring metrics"""
    try:
        return metrics_collector.get_monitoring_metrics()
    except Exception as e:
        logger.error(f"Error getting monitoring metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics/performance")
async def performance_metrics():
    """Get performance metrics"""
    try:
        return metrics_collector.get_performance_metrics()
    except Exception as e:
        logger.error(f"Error getting performance metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics/security")
async def security_metrics():
    """Get security metrics"""
    try:
        return metrics_collector.get_security_metrics()
    except Exception as e:
        logger.error(f"Error getting security metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics/prometheus")
async def prometheus_metrics():
    """Get metrics in Prometheus format"""
    try:
        return PlainTextResponse(metrics_collector.get_prometheus_metrics())
    except Exception as e:
        logger.error(f"Error getting Prometheus metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.API_HOST, port=config.API_PORT)