import pytest
from agents.sales_agents import SalesManager, SalesLeadGenerationEmployee
from agents.customer_service_agents import CustomerServiceManager
from agents.billing_agents import BillingManager
from core.orchestrator import AgentOrchestrator
from metrics.collector import metrics_collector
import os

# Skip tests if OpenAI API key is not set
pytestmark = pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY"),
    reason="OpenAI API key not set"
)

class TestAgents:
    """Test cases for agent functionality"""

    def test_sales_manager_creation(self):
        """Test Sales Manager agent creation"""
        manager = SalesManager()
        assert manager.name == "Sales Manager"
        assert manager.role == "Manager"
        assert manager.department == "Sales"

    def test_sales_lead_employee_creation(self):
        """Test Sales Lead Generation Employee creation"""
        employee = SalesLeadGenerationEmployee()
        assert employee.name == "Lead Generation Specialist"
        assert employee.role == "Employee"
        assert employee.department == "Sales"

    def test_customer_service_manager_creation(self):
        """Test Customer Service Manager creation"""
        manager = CustomerServiceManager()
        assert manager.name == "Customer Service Manager"
        assert manager.role == "Manager"
        assert manager.department == "Customer Service"

    def test_billing_manager_creation(self):
        """Test Billing Manager creation"""
        manager = BillingManager()
        assert manager.name == "Billing Manager"
        assert manager.role == "Manager"
        assert manager.department == "Billing"

class TestOrchestrator:
    """Test cases for agent orchestrator"""

    def test_orchestrator_creation(self):
        """Test orchestrator initialization"""
        orch = AgentOrchestrator()
        assert len(orch.agents) == 9  # 3 departments * 3 agents each
        assert len(orch.departments) == 3

    def test_get_agent(self):
        """Test getting specific agents"""
        orch = AgentOrchestrator()

        # Test getting manager
        manager = orch.get_agent("sales", "manager")
        assert manager is not None
        assert manager.name == "Sales Manager"

        # Test getting employee
        employee = orch.get_agent("sales", "employee", "lead_generation")
        assert employee is not None
        assert employee.name == "Lead Generation Specialist"

    def test_route_task(self):
        """Test task routing"""
        orch = AgentOrchestrator()

        # Test routing to sales department
        result = orch.route_task("sales", "Find new leads for our product")
        assert "agent" in result
        assert result["department"] == "sales"

class TestMetrics:
    """Test cases for metrics collection"""

    def test_metrics_recording(self):
        """Test metrics recording"""
        # Record some test metrics
        metrics_collector.record_request("sales", "manager", "success")
        metrics_collector.record_response_time("sales", "manager", 1.5)

        # Get monitoring metrics
        monitoring = metrics_collector.get_monitoring_metrics()
        assert "system_status" in monitoring
        assert monitoring["system_status"] == "operational"

    def test_performance_metrics(self):
        """Test performance metrics"""
        performance = metrics_collector.get_performance_metrics()
        assert "timestamp" in performance
        assert "average_response_time" in performance

    def test_security_metrics(self):
        """Test security metrics"""
        # Record a security event
        metrics_collector.record_security_event("authentication", {"ip": "192.168.1.1"})

        security = metrics_collector.get_security_metrics()
        assert "total_security_events_24h" in security
        assert security["total_security_events_24h"] >= 0

if __name__ == "__main__":
    pytest.main([__file__])