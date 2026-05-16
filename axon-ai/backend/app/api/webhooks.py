from fastapi import APIRouter, Request, HTTPException
from app.agents.deliver import deliver_service
from app.database import supabase
import hmac
import hashlib
from app.config import settings
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/razorpay")
async def razorpay_webhook(request: Request):
    """
    Handles payment.captured from Razorpay.
    """
    payload = await request.body()
    signature = request.headers.get("x-razorpay-signature")
    
    if not signature:
        raise HTTPException(status_code=400, detail="Missing signature")
        
    expected_signature = hmac.new(
        settings.razorpay_key_secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    
    if not hmac.compare_digest(expected_signature, signature):
        raise HTTPException(status_code=400, detail="Invalid signature")
        
    data = await request.json()
    event = data.get("event")
    
    if event == "payment.captured":
        # Extract client info from notes/payload
        # Mocking extraction
        payment_entity = data.get("payload", {}).get("payment", {}).get("entity", {})
        client_id = payment_entity.get("notes", {}).get("client_id")
        service_type = payment_entity.get("notes", {}).get("service_type")
        
        if client_id and service_type:
            logger.info(f"Payment captured for client {client_id}. Starting delivery.")
            deliver_service(client_id, service_type)
            
    return {"status": "ok"}

@router.post("/calendly")
async def calendly_webhook(request: Request):
    """
    Handles Calendly invitee.created events.
    """
    data = await request.json()
    event = data.get("event")
    
    if event == "invitee.created":
        email = data.get("payload", {}).get("email")
        if email:
            logger.info(f"Call booked by {email}")
            # Update lead status
            supabase.table("leads").update({"status": "call_booked"}).eq("email", email).execute()
            
    return {"status": "ok"}
