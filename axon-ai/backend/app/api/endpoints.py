from fastapi import APIRouter
from app.database import supabase

router = APIRouter()

@router.get("/stats")
def get_dashboard_stats():
    """
    Returns aggregate stats for the dashboard.
    """
    try:
        leads_res = supabase.table("leads").select("id", count="exact").execute()
        total_leads = leads_res.count if leads_res.count else 0
        
        clients_res = supabase.table("clients").select("id, monthly_mrr").eq("status", "active").execute()
        active_clients = len(clients_res.data)
        
        current_mrr = sum(float(c.get("monthly_mrr", 0)) for c in clients_res.data)
        
        contacted_res = supabase.table("leads").select("id", count="exact").eq("status", "contacted").execute()
        contacted_today = contacted_res.count if contacted_res.count else 0
        
        return {
            "total_leads": total_leads,
            "active_clients": active_clients,
            "current_mrr": current_mrr,
            "contacted_today": contacted_today
        }
    except Exception as e:
        return {"error": str(e)}

@router.post("/trigger/fetch_leads")
def manual_fetch_leads():
    from app.agents.lead_gen import fetch_new_leads
    fetch_new_leads()
    return {"status": "triggered"}
