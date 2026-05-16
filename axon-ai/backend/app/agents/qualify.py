from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from app.config import settings
from app.database import supabase
import json
import logging

logger = logging.getLogger(__name__)

llm = Ollama(model="llama3.2:3b", base_url=settings.ollama_base_url)

qualify_prompt = PromptTemplate(
    input_variables=["reply_text"],
    template="""
Analyze the following email reply from a potential B2B client regarding an AI automation service.
Output a JSON object with the following schema exactly:
{{
    "score": <integer from 1 to 10>,
    "intent": "<interested/not_interested/needs_more_info>",
    "suggested_action": "<book_call/send_pricing/nurture/close>"
}}

Reply:
"{reply_text}"

JSON Output:
"""
)

def process_unread_replies():
    """
    Checks Gmail for replies. For each, uses Ollama to score and update status.
    """
    # Mocking Gmail API fetch for unread replies
    # In production, use googleapiclient.discovery.build('gmail', 'v1', credentials=creds)
    mock_replies = []
    
    for reply in mock_replies:
        lead_email = reply.get("from")
        reply_text = reply.get("body")
        
        # Find lead
        lead_res = supabase.table("leads").select("*").eq("email", lead_email).execute()
        if not lead_res.data:
            continue
            
        lead = lead_res.data[0]
        
        try:
            prompt = qualify_prompt.format(reply_text=reply_text)
            response = llm.invoke(prompt)
            
            # Basic json extraction
            start_idx = response.find("{")
            end_idx = response.rfind("}") + 1
            if start_idx != -1 and end_idx != 0:
                json_str = response[start_idx:end_idx]
                analysis = json.loads(json_str)
                
                score = analysis.get("score", 0)
                
                # Update DB
                supabase.table("leads").update({"score": score}).eq("id", lead["id"]).execute()
                
                if score >= 7:
                    # Send calendly link
                    supabase.table("leads").update({"status": "qualified"}).eq("id", lead["id"]).execute()
                    send_calendly_link(lead_email)
                elif 4 <= score <= 6:
                    send_pricing(lead_email)
                else:
                    supabase.table("leads").update({"status": "cold"}).eq("id", lead["id"]).execute()
                    
        except Exception as e:
            logger.error(f"Error processing reply from {lead_email}: {e}")

def send_calendly_link(email: str):
    logger.info(f"Sending Calendly link to {email}")
    pass

def send_pricing(email: str):
    logger.info(f"Sending pricing page to {email}")
    pass
