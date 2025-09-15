from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import openai
import os
from datetime import datetime
import time

class BaseAgent(ABC):
    """Base class for all agents using Google ADK and OpenAI"""

    def __init__(self, name: str, role: str, department: str, prompt_template: str):
        self.name = name
        self.role = role
        self.department = department
        self.prompt_template = prompt_template
        self.openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.conversation_history = []
        self.metrics = {
            "requests_processed": 0,
            "response_times": [],
            "errors": 0
        }

    @abstractmethod
    def process_task(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process a task specific to the agent's role"""
        pass

    def generate_response(self, user_input: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Generate response using OpenAI API"""
        start_time = time.time()

        try:
            # Build the full prompt
            full_prompt = f"{self.prompt_template}\n\nUser: {user_input}"

            if context:
                full_prompt += f"\n\nContext: {context}"

            # Add conversation history
            if self.conversation_history:
                history = "\n".join([f"User: {h['user']}\nAgent: {h['agent']}" for h in self.conversation_history[-5:]])
                full_prompt += f"\n\nRecent Conversation:\n{history}"

            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.prompt_template},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=500,
                temperature=0.7
            )

            response_text = response.choices[0].message.content.strip()

            # Update metrics
            response_time = time.time() - start_time
            self.metrics["requests_processed"] += 1
            self.metrics["response_times"].append(response_time)

            # Update conversation history
            self.conversation_history.append({
                "user": user_input,
                "agent": response_text,
                "timestamp": datetime.now().isoformat()
            })

            return response_text

        except Exception as e:
            self.metrics["errors"] += 1
            return f"I apologize, but I encountered an error: {str(e)}. Please try again."

    def get_metrics(self) -> Dict[str, Any]:
        """Get agent performance metrics"""
        avg_response_time = sum(self.metrics["response_times"]) / len(self.metrics["response_times"]) if self.metrics["response_times"] else 0
        return {
            "name": self.name,
            "role": self.role,
            "department": self.department,
            "requests_processed": self.metrics["requests_processed"],
            "average_response_time": avg_response_time,
            "errors": self.metrics["errors"]
        }

    def reset_metrics(self):
        """Reset agent metrics"""
        self.metrics = {
            "requests_processed": 0,
            "response_times": [],
            "errors": 0
        }