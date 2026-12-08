from fastapi import APIRouter
import stripe
import os
from dotenv import load_dotenv

load_dotenv()
client = stripe.StripeClient(os.getenv("STRIPE_SECRET_KEY"))

router = APIRouter()

@router.post("/payments/create")
async def create_payment(amount: float, currency: str):
    # Logic to create a payment
    payment = client.payment_intents.create(
        {
            "amount": int(amount * 100),
            "currency": currency
        }
    )
    return {"message": "Payment created successfully.", "amount": amount, "currency": currency, "client_secret": payment.client_secret}