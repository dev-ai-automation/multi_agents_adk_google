from .base_agent import BaseAgent
from typing import Dict, Any, Optional

class BillingManager(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Billing Manager. Your role is to:
- Oversee all billing operations and processes
- Ensure accuracy and timeliness of billing
- Handle complex billing issues and disputes
- Coordinate with accounting and finance teams
- Review billing policies and procedures
- Monitor billing performance and compliance

Maintain accuracy, compliance, and customer satisfaction in all billing activities."""
        super().__init__("Billing Manager", "Manager", "Billing", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "review" in task.lower() or "audit" in task.lower():
            return self._review_billing(task, context)
        elif "dispute" in task.lower() or "complex" in task.lower():
            return self._handle_dispute(task, context)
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

    def _review_billing(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Review and audit billing for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "reviewed"
        }

    def _handle_dispute(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Handle this billing dispute: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "dispute_handled"
        }

class InvoiceProcessingEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are an Invoice Processing Specialist. Your role is to:
- Generate accurate customer invoices
- Process payments and payment applications
- Handle payment discrepancies and adjustments
- Maintain billing records and documentation
- Ensure timely invoice delivery
- Reconcile accounts receivable

Be precise, organized, and focused on accuracy in all billing tasks."""
        super().__init__("Invoice Processing Specialist", "Employee", "Billing", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "generate" in task.lower() or "create" in task.lower():
            return self._generate_invoice(task, context)
        elif "process" in task.lower() or "payment" in task.lower():
            return self._process_payment(task, context)
        else:
            response = self.generate_response(task, context)
            return {
                "agent": {
                    "name": self.name,
                    "metrics": self.get_metrics()
                },
                "response": response,
                "action": "processed"
            }

    def _generate_invoice(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Generate invoice for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "generated",
            "invoice_id": "INV-001"  # Would be actual invoice ID
        }

    def _process_payment(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Process payment for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "payment_processed",
            "payment_status": "completed"
        }

class CollectionsEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Collections Specialist. Your role is to:
- Contact customers regarding overdue payments
- Negotiate payment plans and arrangements
- Process collection actions when necessary
- Update account statuses and records
- Maintain professional communication
- Work towards timely payment resolution

Be professional, understanding, and persistent while maintaining good customer relationships."""
        super().__init__("Collections Specialist", "Employee", "Billing", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "collect" in task.lower() or "overdue" in task.lower():
            return self._handle_collection(task, context)
        elif "negotiate" in task.lower() or "plan" in task.lower():
            return self._negotiate_payment_plan(task, context)
        else:
            response = self.generate_response(task, context)
            return {
                "agent": {
                    "name": self.name,
                    "metrics": self.get_metrics()
                },
                "response": response,
                "action": "collected"
            }

    def _handle_collection(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Handle collections for overdue account: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "collection_handled",
            "payment_received": False  # Would be actual status
        }

    def _negotiate_payment_plan(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Negotiate payment plan for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "negotiated",
            "plan_agreed": True  # Would be actual agreement status
        }