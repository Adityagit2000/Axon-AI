from app.database import supabase
from langchain_community.llms import Ollama
from app.config import settings
import logging
import json

logger = logging.getLogger(__name__)

llm = Ollama(model="llama3.2:3b", base_url=settings.ollama_base_url)

def deliver_service(client_id: str, service_type: str):
    """
    Automates delivery based on the paid service.
    """
    client_res = supabase.table("clients").select("*").eq("id", client_id).execute()
    if not client_res.data:
        return
        
    client = client_res.data[0]
    
    deliverable = {
        "client_id": client_id,
        "service_type": service_type,
        "status": "delivered",
        "credentials": {},
        "dashboard_url": ""
    }
    
    if service_type == "AI Chatbot":
        # Generate an HTML embed code using Ollama to customize it
        prompt = f"Generate 5 FAQ questions and answers for a chatbot for a {client['company_name']}."
        faqs = llm.invoke(prompt)
        
        embed_code = f"""
        <div id="axon-chat-widget"></div>
        <script src="https://your-domain.com/widget.js" data-client="{client_id}"></script>
        """
        deliverable["credentials"]["embed_code"] = embed_code
        deliverable["credentials"]["faqs"] = faqs
        
    elif service_type == "Lead Gen Bot":
        # Provide a Python script snippet or n8n config
        script = "# Python script for lead gen...\nimport requests\nprint('Running lead gen')"
        deliverable["credentials"]["script"] = script
        
    elif service_type == "AI Content Engine":
        # Schedule the first content generation
        deliverable["credentials"]["schedule"] = "Weekly on Monday"
        deliverable["dashboard_url"] = "https://your-domain.com/client-dashboard"
        
    elif service_type == "HR Screening Bot":
        # Generate interview questions
        prompt = f"Generate 5 interview questions for a general role at {client['company_name']}."
        questions = llm.invoke(prompt)
        deliverable["credentials"]["questions"] = questions
        deliverable["credentials"]["form_url"] = "https://tally.so/r/template"
        
    elif service_type == "Full AI Automation Audit":
        # Provide next steps and n8n json
        deliverable["credentials"]["n8n_json"] = '{"nodes": []}'
        deliverable["credentials"]["next_steps"] = "Check email for onboarding form."
        
    # Save deliverable
    supabase.table("deliverables").insert(deliverable).execute()
    
    # Update client status
    supabase.table("clients").update({"status": "active"}).eq("id", client_id).execute()
    
    # Send email with deliverable
    logger.info(f"Delivered {service_type} to {client['company_name']}")
    return deliverable
