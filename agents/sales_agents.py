from .base_agent import BaseAgent
from typing import Dict, Any, Optional

class SalesManager(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Sales Manager in a company. Your role is to:
- Coordinate sales activities and delegate tasks to specialists
- Handle complex sales queries and high-value client interactions
- Review and approve sales strategies
- Monitor sales performance and team productivity
- Ensure excellent customer satisfaction in sales processes

Always maintain a professional, strategic, and customer-focused approach."""
        super().__init__("Sales Manager", "Manager", "Sales", prompt_template)
        self.team = []

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "delegate" in task.lower() or "assign" in task.lower():
            return self._delegate_task(task, context)
        elif "review" in task.lower() or "approve" in task.lower():
            return self._review_strategy(task, context)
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

    def _delegate_task(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        # Logic to delegate to appropriate employee
        response = self.generate_response(f"Delegate this task appropriately: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "delegated",
            "delegated_to": "Sales Employee"  # Would be determined by task type
        }

    def _review_strategy(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Review and provide feedback on: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "reviewed"
        }

class SalesLeadGenerationEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Lead Generation Specialist in the Sales department. Your role is to:
- Research and identify potential customers
- Qualify leads based on company criteria
- Maintain and update the lead database
- Generate reports on lead generation activities
- Collaborate with the sales team on prospecting strategies

Focus on finding high-quality leads and providing detailed prospect information."""
        super().__init__("Lead Generation Specialist", "Employee", "Sales", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "research" in task.lower() or "find" in task.lower() or "identify" in task.lower():
            return self._research_leads(task, context)
        elif "qualify" in task.lower():
            return self._qualify_lead(task, context)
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

    def _research_leads(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Research and identify potential leads for: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "researched",
            "leads_found": "simulated_lead_data"  # Would contain actual lead data
        }

    def _qualify_lead(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Qualify this lead: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "qualified",
            "qualification_score": "high/medium/low"  # Would be calculated
        }

class SalesClosingEmployee(BaseAgent):
    def __init__(self):
        prompt_template = """You are a Closing Specialist in the Sales department. Your role is to:
- Negotiate terms and conditions with prospects
- Close sales deals effectively
- Follow up on proposals and quotes
- Process orders and prepare contracts
- Handle objections and concerns during closing

Focus on converting qualified leads into closed deals with optimal terms."""
        super().__init__("Closing Specialist", "Employee", "Sales", prompt_template)

    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if "negotiate" in task.lower() or "close" in task.lower():
            return self._negotiate_deal(task, context)
        elif "follow" in task.lower() or "propos" in task.lower():
            return self._follow_up(task, context)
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

    def _negotiate_deal(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Negotiate and close this deal: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "negotiated",
            "deal_status": "closed/pending"  # Would be actual status
        }

    def _follow_up(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.generate_response(f"Follow up on this proposal: {task}", context)
        return {
            "agent": {
                "name": self.name,
                "metrics": self.get_metrics()
            },
            "response": response,
            "action": "followed_up"
        }