from app.database import supabase
import logging

logger = logging.getLogger(__name__)

def process_monthly_retention():
    """
    Iterate over active clients, generate usage reports, and check upsell logic.
    """
    logger.info("Running monthly retention checks")
    
    clients_res = supabase.table("clients").select("*").eq("status", "active").execute()
    clients = clients_res.data
    
    for client in clients:
        # Generate mock usage report
        usage = 85 # Mock usage percentage
        
        if usage > 80:
            send_upsell_email(client)
            
        if client.get("payment_status") == "failed":
            send_payment_reminder(client)
            
def send_upsell_email(client):
    logger.info(f"Sending upsell email to {client.get('company_name')}")

def send_payment_reminder(client):
    logger.info(f"Sending payment reminder to {client.get('company_name')}")
