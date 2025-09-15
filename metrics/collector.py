from typing import Dict, Any, List
import time
from datetime import datetime, timedelta
import logging
from prometheus_client import Counter, Histogram, Gauge, generate_latest
import json

logger = logging.getLogger(__name__)

class MetricsCollector:
    """Collects and manages metrics for the multi-agent system"""

    def __init__(self):
        # Prometheus metrics
        self.requests_total = Counter(
            'agent_requests_total',
            'Total number of agent requests',
            ['department', 'agent_type', 'status']
        )

        self.response_time = Histogram(
            'agent_response_time_seconds',
            'Response time for agent requests',
            ['department', 'agent_type']
        )

        self.active_agents = Gauge(
            'active_agents_total',
            'Number of active agents',
            ['department']
        )

        self.errors_total = Counter(
            'agent_errors_total',
            'Total number of agent errors',
            ['department', 'agent_type', 'error_type']
        )

        # In-memory storage for custom metrics
        self.custom_metrics = {
            "security_events": [],
            "performance_logs": [],
            "monitoring_data": []
        }

        # Initialize department gauges
        self._init_department_gauges()

    def _init_department_gauges(self):
        """Initialize gauges for each department"""
        departments = ["sales", "customer_service", "billing"]
        for dept in departments:
            self.active_agents.labels(department=dept).set(3)  # Manager + 2 employees

    def record_request(self, department: str, agent_type: str, status: str = "success"):
        """Record an agent request"""
        self.requests_total.labels(
            department=department,
            agent_type=agent_type,
            status=status
        ).inc()

    def record_response_time(self, department: str, agent_type: str, duration: float):
        """Record response time"""
        self.response_time.labels(
            department=department,
            agent_type=agent_type
        ).observe(duration)

    def record_error(self, department: str, agent_type: str, error_type: str = "unknown"):
        """Record an error"""
        self.errors_total.labels(
            department=department,
            agent_type=agent_type,
            error_type=error_type
        ).inc()

    def record_security_event(self, event_type: str, details: Dict[str, Any]):
        """Record a security event"""
        event = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "details": details
        }
        self.custom_metrics["security_events"].append(event)

        # Keep only last 1000 events
        if len(self.custom_metrics["security_events"]) > 1000:
            self.custom_metrics["security_events"] = self.custom_metrics["security_events"][-1000:]

    def record_performance_log(self, agent_name: str, metric_type: str, value: float):
        """Record a performance metric"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent_name,
            "metric_type": metric_type,
            "value": value
        }
        self.custom_metrics["performance_logs"].append(log_entry)

        # Keep only last 1000 logs
        if len(self.custom_metrics["performance_logs"]) > 1000:
            self.custom_metrics["performance_logs"] = self.custom_metrics["performance_logs"][-1000:]

    def get_monitoring_metrics(self) -> Dict[str, Any]:
        """Get monitoring metrics"""
        # Calculate total requests properly
        total_requests = 0
        try:
            # Sum all counter values across all labels
            for metric in self.requests_total._metrics.values():
                total_requests += metric._value
        except:
            total_requests = 0

        return {
            "system_status": "operational",
            "timestamp": datetime.now().isoformat(),
            "uptime": "TBD",  # Would need to track system start time
            "total_requests": total_requests,
            "active_departments": 3,
            "total_agents": 9  # 3 departments * 3 agents each
        }

    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get performance metrics"""
        # Calculate averages from histogram
        performance_data = {
            "timestamp": datetime.now().isoformat(),
            "average_response_time": self._calculate_avg_response_time(),
            "requests_per_minute": self._calculate_requests_per_minute(),
            "error_rate": self._calculate_error_rate(),
            "throughput": self._calculate_throughput()
        }

        return performance_data

    def get_security_metrics(self) -> Dict[str, Any]:
        """Get security metrics"""
        security_events = self.custom_metrics["security_events"]

        # Analyze security events
        event_types = {}
        recent_events = []

        # Get events from last 24 hours
        cutoff = datetime.now() - timedelta(hours=24)
        for event in security_events:
            event_time = datetime.fromisoformat(event["timestamp"])
            if event_time > cutoff:
                event_types[event["type"]] = event_types.get(event["type"], 0) + 1
                recent_events.append(event)

        return {
            "timestamp": datetime.now().isoformat(),
            "total_security_events_24h": len(recent_events),
            "events_by_type": event_types,
            "recent_events": recent_events[-10:],  # Last 10 events
            "suspicious_activities": len([e for e in recent_events if "suspicious" in e["type"].lower()])
        }

    def _calculate_avg_response_time(self) -> float:
        """Calculate average response time across all agents"""
        # This is a simplified calculation
        # In a real implementation, you'd aggregate from the histogram
        return 2.5  # Placeholder

    def _calculate_requests_per_minute(self) -> float:
        """Calculate requests per minute"""
        # This would be calculated from recent request counts
        return 15.3  # Placeholder

    def _calculate_error_rate(self) -> float:
        """Calculate error rate"""
        total_requests = 0
        total_errors = 0

        try:
            # Sum all request counter values
            for metric in self.requests_total._metrics.values():
                total_requests += metric._value

            # Sum all error counter values
            for metric in self.errors_total._metrics.values():
                total_errors += metric._value
        except:
            pass

        return (total_errors / total_requests) * 100 if total_requests > 0 else 0

    def _calculate_throughput(self) -> float:
        """Calculate system throughput"""
        return 150.7  # Placeholder - requests per minute

    def get_prometheus_metrics(self) -> str:
        """Get metrics in Prometheus format"""
        return generate_latest()

    def reset_metrics(self):
        """Reset all metrics"""
        # Reset Prometheus metrics
        self.requests_total._metrics.clear()
        self.errors_total._metrics.clear()
        # Note: Histograms and gauges would need different reset logic

        # Reset custom metrics
        self.custom_metrics = {
            "security_events": [],
            "performance_logs": [],
            "monitoring_data": []
        }

        # Re-initialize department gauges
        self._init_department_gauges()

        logger.info("All metrics have been reset")

# Global metrics collector instance
metrics_collector = MetricsCollector()