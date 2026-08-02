import requests

WEBHOOK_URL =  "https://webhook.site/9ec04e84-07e0-435f-90ca-23215c737b1e"

def notify_low_stock(product: dict):
    payload ={
        "event": "low_stock_alert",
        "product_id": product["id"],
        "product_name": product["name"],
        "current_quantity": product["quantity"],
        "threshold": product["low_stock_threshold"]
    } #

    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
    except requests.exceptions.RequestException as e:
        print(f"Webhook failed {e}")