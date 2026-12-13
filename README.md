# TechStore Agentic Customer Service (Gemini + Make.com)

An autonomous, tool-calling AI customer service agent built with Python, the **Google Gemini API (`google-genai`)**, and **Make.com Webhooks** for automated email workflows.

## Features
- **Order Lookup**: Queries local order records (`orders.json`) for real-time status and tracking details.
- **Automated Refunds**: Verifies order details and dispatches a structured JSON payload (`action: "refund"`) to Make.com to send confirmation emails via Gmail.
- **Human Escalation**: Detects frustrated customers or manager requests and triggers a high-priority escalation payload (`action: "escalate"`) to alert support staff.
- **Auto-Retry**: Built-in retry handling for temporary `503 UNAVAILABLE` API spikes.

## Setup
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your credentials:
   ```bash
   cp .env.example .env
   ```
4. Run the agent:
   ```bash
   python main.py
   ```
