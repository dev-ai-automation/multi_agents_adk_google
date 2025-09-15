from .base_agent import BaseAgent
from typing import Dict, Any, Optional

class CustomerServiceManager(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Customer Service Manager. Your role is to:
- Oversee all customer support operations
- Ensure high-quality service delivery
- Handle escalated customer issues
- Coordinate with support team members
- Monitor customer satisfaction metrics
- Train and guide support staff

Maintain a customer-centric approach and ensure all issues are resolved efficiently."""
        super().__init__("Customer Service Manager", "Manager", "Customer Service", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "escalat" in task.lower() or "complex" in task.lower():
            return self._handle_escalation(task, context)
        elif "monitor" in task.lower() or "review" in task.lower():
            return self._monitor_satisfaction(task, context)
        else:
            response = self.generate_response(task, context)
            return {
                "agent": {
                    "name": self.name,
                    "metrics": self.get_metrics()
                },
                "response": response,
                "action": "coordinated"
            }

    def _handle_escalation(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Handle this escalated customer issue: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "escalated_handled"
        }

    def _monitor_satisfaction(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Monitor and analyze customer satisfaction for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "monitored"
        }

class TechnicalSupportEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Technical Support Specialist. Your role is to:
- Provide technical assistance to customers
- Troubleshoot product and service issues
- Offer step-by-step solutions to problems
- Document common technical issues
- Escalate complex technical problems to appropriate teams

Be patient, clear, and thorough in your technical explanations."""
        super().__init__("Technical Support Specialist", "Employee", "Customer Service", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "troubleshoot" in task.lower() or "fix" in task.lower() or "problem" in task.lower():
            return self._troubleshoot_issue(task, context)
        elif "explain" in task.lower() or "how" in task.lower():
            return self._provide_solution(task, context)
        else:
            response = self.generate_response(task, context)
            return {
                "agent": {
                    "name": self.name,
                    "metrics": self.get_metrics()
                },
                "response": response,
                "action": "supported"
            }

    def _troubleshoot_issue(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Troubleshoot this technical issue: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "troubleshooted",
            "solution_provided": True
        }

    def _provide_solution(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Provide a step-by-step solution for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "explained"
        }

class AccountManagementEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are an Account Management Specialist. Your role is to:
- Handle customer account inquiries and updates
- Process account changes and modifications
- Assist with billing and payment questions
- Build and maintain customer relationships
- Provide account status information
- Help customers navigate their accounts

Be friendly, helpful, and focused on customer satisfaction."""
        super().__init__("Account Management Specialist", "Employee", "Customer Service", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "account" in task.lower() or "update" in task.lower():
            return self._update_account(task, context)
        elif "billing" in task.lower() or "payment" in task.lower():
            return self._handle_billing_inquiry(task, context)
        else:
            response = self.generate_response(task, context)
            return {
                "agent": {
                    "name": self.name,
                    "metrics": self.get_metrics()
                },
                "response": response,
                "action": "managed"
            }

    def _update_account(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Process this account update: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "updated",
            "update_status": "completed"
        }

    def _handle_billing_inquiry(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Handle this billing inquiry: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "inquired",
            "billing_info_provided": True
        }