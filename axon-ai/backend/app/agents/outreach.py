from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from app.config import settings
from app.database import supabase
from app.rag.vector_store import vector_store
import logging

logger = logging.getLogger(__name__)

llm = Ollama(model="llama3.2:3b", base_url=settings.ollama_base_url)

email_prompt = PromptTemplate(
    input_variables=["company_name", "industry", "context", "examples"],
    template="""
You are an expert B2B sales AI. Write a short, highly personalized cold email to {company_name} operating in the {industry} industry.
Keep it under 100 words. Be conversational, not overly formal.

Here is context about them: {context}

Here are successful past examples you should emulate:
{examples}

Output only the Subject line and the Body.
Format:
Subject: <subject>
Body: <body>
"""
)

def send_outreach_email(lead_id: str):
    """
    Generates and sends an outreach email using RAG and local Ollama.
    """
    # Fetch lead
    lead_res = supabase.table("leads").select("*").eq("id", lead_id).execute()
    if not lead_res.data:
        return {"status": "error", "message": "Lead not found"}
        
    lead = lead_res.data[0]
    
    # RAG Search for similar successful outreaches
    query = f"Successful cold email for {lead.get('industry')} offering AI automation"
    similar_docs = vector_store.search(query, limit=2)
    examples = "\n\n".join([doc.get("content", "") for doc in similar_docs])
    
    # Generate email
    prompt = email_prompt.format(
        company_name=lead.get("company_name"),
        industry=lead.get("industry"),
        context=lead.get("rag_context", ""),
        examples=examples
    )
    
    try:
        response = llm.invoke(prompt)
        
        # Parse subject and body
        lines = response.split("\n")
        subject = "AI Automation tailored for you"
        body = response
        
        for line in lines:
            if line.lower().startswith("subject:"):
                subject = line[8:].strip()
                break
                
        # TODO: Implement Gmail API sending here using `google-api-python-client`
        # For now, simulate sending
        logger.info(f"Sending email to {lead.get('email')}: {subject}")
        
        # Log outreach
        supabase.table("outreach_log").insert({
            "lead_id": lead_id,
            "subject": subject,
            "body": body,
            "status": "sent"
        }).execute()
        
        # Update lead status
        supabase.table("leads").update({"status": "contacted"}).eq("id", lead_id).execute()
        
        return {"status": "success"}
    except Exception as e:
        logger.error(f"Failed to generate/send outreach: {e}")
        return {"status": "error", "message": str(e)}
