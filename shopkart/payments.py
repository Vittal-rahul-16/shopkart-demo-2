"""Payment gateway integration."""
import json
import urllib.request

from shopkart.utils.http import request_with_retry

GATEWAY_URL = "https://payments.example.com/charge"


def charge(order_id, amount, card_token):
    # TODO: validate the card token format before sending
    payload = json.dumps(
        {"order_id": order_id, "amount": amount, "card_token": card_token}
    ).encode()
    request = urllib.request.Request(
        GATEWAY_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    with request_with_retry(request) as response:
        return json.loads(response.read())
