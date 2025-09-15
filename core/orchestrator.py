from typing import Dict, Any, Optional
from agents.sales_agents import SalesManager, SalesLeadGenerationEmployee, SalesClosingEmployee
from agents.customer_service_agents import CustomerServiceManager, TechnicalSupportEmployee, AccountManagementEmployee
from agents.billing_agents import BillingManager, InvoiceProcessingEmployee, CollectionsEmployee
import logging

logger = logging.getLogger(__name__)

class AgentOrchestrator:
    """Orchestrates all agents in the multi-agent system"""

    def __init__(self):
        self.agents = {}
        self.departments = {
            "sales": {
                "manager": SalesManager(),
                "employees": {
                    "lead_generation": SalesLeadGenerationEmployee(),
                    "closing": SalesClosingEmployee()
                }
            },
            "customer_service": {
                "manager": CustomerServiceManager(),
                "employees": {
                    "technical_support": TechnicalSupportEmployee(),
                    "account_management": AccountManagementEmployee()
                }
            },
            "billing": {
                "manager": BillingManager(),
                "employees": {
                    "invoice_processing": InvoiceProcessingEmployee(),
                    "collections": CollectionsEmployee()
                }
            }
        }

        # Register all agents
        for dept_name, dept_data in self.departments.items():
            self.agents[f"{dept_name}_manager"] = dept_data["manager"]
            for emp_name, emp_agent in dept_data["employees"].items():
                self.agents[f"{dept_name}_{emp_name}"] = emp_agent

        logger.info(f"Initialized {len(self.agents)} agents across {len(self.departments)} departments")

    def get_agent(self, department: str, role: str, employee_type: Optional[str] = None) -> Optional[Any]:
        """Get a specific agent by department, role, and employee type"""
        if role == "manager":
            return self.departments.get(department, {}).get("manager")
        elif role == "employee" and employee_type:
            return self.departments.get(department, {}).get("employees", {}).get(employee_type)
        return None

    def route_task(self, department: str, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Route a task to the appropriate agent in a department"""
        if department not in self.departments:
            return {
                "error": f"Department '{department}' not found",
                "available_departments": list(self.departments.keys())
            }

        dept_data = self.departments[department]

        # Simple routing logic - can be enhanced with ML
        if any(keyword in task.lower() for keyword in ["delegate", "coordinate", "review", "strategy", "complex", "escalate"]):
            agent = dept_data["manager"]
            agent_type = "manager"
        elif department == "sales":
            if any(keyword in task.lower() for keyword in ["lead", "research", "find", "identify", "qualify"]):
                agent = dept_data["employees"]["lead_generation"]
                agent_type = "lead_generation"
            elif any(keyword in task.lower() for keyword in ["close", "negotiate", "deal", "contract"]):
                agent = dept_data["employees"]["closing"]
                agent_type = "closing"
            else:
                agent = dept_data["manager"]
                agent_type = "manager"
        elif department == "customer_service":
            if any(keyword in task.lower() for keyword in ["technical", "troubleshoot", "fix", "error", "problem"]):
                agent = dept_data["employees"]["technical_support"]
                agent_type = "technical_support"
            elif any(keyword in task.lower() for keyword in ["account", "billing", "update", "change"]):
                agent = dept_data["employees"]["account_management"]
                agent_type = "account_management"
            else:
                agent = dept_data["manager"]
                agent_type = "manager"
        elif department == "billing":
            if any(keyword in task.lower() for keyword in ["invoice", "generate", "create", "payment", "process"]):
                agent = dept_data["employees"]["invoice_processing"]
                agent_type = "invoice_processing"
            elif any(keyword in task.lower() for keyword in ["collect", "overdue", "debt", "payment plan"]):
                agent = dept_data["employees"]["collections"]
                agent_type = "collections"
            else:
                agent = dept_data["manager"]
                agent_type = "manager"
        else:
            agent = dept_data["manager"]
            agent_type = "manager"

        try:
            result = agent.process_task(task, context)
            result["department"] = department
            result["agent_type"] = agent_type
            logger.info(f"Task routed to {agent.name} in {department} department")
            return result
        except Exception as e:
            logger.error(f"Error processing task with {agent.name}: {str(e)}")
            return {
                "error": f"Failed to process task: {str(e)}",
                "agent": {
                    "name": agent.name,
                    "metrics": agent.get_metrics()
                },
                "department": department
            }

    def get_all_agents_status(self) -> Dict[str, Any]:
        """Get status and metrics for all agents"""
        status = {}
        for agent_key, agent in self.agents.items():
            status[agent_key] = {
                "name": agent.name,
                "role": agent.role,
                "department": agent.department,
                "metrics": agent.get_metrics()
            }
        return status

    def get_department_agents(self, department: str) -> Dict[str, Any]:
        """Get all agents in a specific department"""
        if department not in self.departments:
            return {"error": f"Department '{department}' not found"}

        dept_data = self.departments[department]
        agents_info = {
            "manager": {
                "name": dept_data["manager"].name,
                "metrics": dept_data["manager"].get_metrics()
            },
            "employees": {}
        }

        for emp_type, emp_agent in dept_data["employees"].items():
            agents_info["employees"][emp_type] = {
                "name": emp_agent.name,
                "metrics": emp_agent.get_metrics()
            }

        return agents_info

    def reset_all_metrics(self):
        """Reset metrics for all agents"""
        for agent in self.agents.values():
            agent.reset_metrics()
        logger.info("All agent metrics reset")