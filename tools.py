import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

ORDERS_FILE = os.path.join(os.path.dirname(__file__), "orders.json")


def _load_orders() -> dict:
    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _send_to_make(payload: dict) -> dict:
    webhook_url = os.getenv("MAKE_WEBHOOK_URL", "").strip()
    if not webhook_url or "your_actual_webhook_id" in webhook_url:
        print(f"\n[DEMO MODE - Make.com Payload]: {json.dumps(payload, indent=2)}")
        return {"status": "demo_sent", "payload": payload}

    try:
        response = requests.post(webhook_url, json=payload, timeout=15)
        response.raise_for_status()
        return {"status": "sent", "http_code": response.status_code, "payload": payload}
    except requests.RequestException as e:
        return {"status": "error", "message": str(e)}


def check_order_status(order_id: str) -> dict:
    """Look up the status, item, price, and delivery details of a customer order."""
    orders = _load_orders()
    order = orders.get(order_id.upper())
    if not order:
        return {"found": False, "message": f"Order {order_id} was not found."}
    return {"found": True, "order_id": order_id.upper(), **order}


def process_refund_via_make(order_id: str, customer_email: str, reason: str) -> dict:
    """Process a refund for a verified order and trigger an automated Make.com workflow."""
    orders = _load_orders()
    order = orders.get(order_id.upper())
    if not order:
        return {"success": False, "message": f"Order {order_id} not found. Cannot process refund."}

    payload = {
        "action": "refund",
        "order_id": order_id.upper(),
        "customer_email": customer_email,
        "amount": order["price"],
        "reason": reason,
    }
    result = _send_to_make(payload)
    return {
        "success": result["status"] in ("sent", "demo_sent"),
        "order_id": order_id.upper(),
        "item": order["item"],
        "amount": order["price"],
        "customer_email": customer_email,
        "make_response": result,
    }


def escalate_to_human_via_make(customer_email: str, issue_summary: str, priority: str = "high") -> dict:
    """Escalate an angry or complex customer issue to a human manager via Make.com."""
    payload = {
        "action": "escalate",
        "customer_email": customer_email,
        "issue_summary": issue_summary,
        "priority": priority,
    }
    result = _send_to_make(payload)
    return {
        "success": result["status"] in ("sent", "demo_sent"),
        "customer_email": customer_email,
        "priority": priority,
        "make_response": result,
    }
