import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import (
    check_order_status,
    process_refund_via_make,
    escalate_to_human_via_make,
)

load_dotenv()

SYSTEM_INSTRUCTION = """You are a helpful, professional customer service AI agent for TechStore.
You have access to tools to:
1. Check order status (check_order_status).
2. Process refunds via Make.com (process_refund_via_make). Always verify the order and require the customer's email and reason before issuing a refund.
3. Escalate issues to a human manager via Make.com (escalate_to_human_via_make) when a customer is angry, dissatisfied, or explicitly asks for a human/manager. Always ask for their email if not provided.

Keep responses concise, polite, and clear."""


class CustomerServiceAgent:
    def __init__(self, model: str = "gemini-3.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing in your .env file.")

        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.chat = self.client.chats.create(
            model=self.model,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                tools=[
                    check_order_status,
                    process_refund_via_make,
                    escalate_to_human_via_make,
                ],
                temperature=0.3,
            ),
        )

    def send_message(self, user_message: str, max_retries: int = 3) -> str:
        for attempt in range(1, max_retries + 1):
            try:
                response = self.chat.send_message(user_message)
                return response.text or "I have processed your request."
            except Exception as e:
                error_str = str(e)
                if "503" in error_str and attempt < max_retries:
                    time.sleep(2 * attempt)
                    continue
                raise
