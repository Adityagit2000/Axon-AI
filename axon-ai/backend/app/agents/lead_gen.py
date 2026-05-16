import requests
from app.config import settings
from app.database import supabase
import logging

logger = logging.getLogger(__name__)

def fetch_new_leads():
    """
    Fetches leads from Google Maps Places API and inserts them into Supabase.
    """
    api_key = settings.google_maps_api_key
    if not api_key:
        logger.error("Google Maps API key not configured.")
        return
        
    queries = ["business software", "marketing agency", "ecommerce store"]
    locations = ["Pune", "Jaipur", "Indore", "Surat"] # Tier 2/3 cities
    
    for loc in locations:
        for query in queries:
            search_url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={query}+in+{loc}&key={api_key}"
            
            try:
                response = requests.get(search_url)
                data = response.json()
                
                if data.get("status") == "OK":
                    results = data.get("results", [])
                    for place in results[:5]: # Take top 5 per combination to stay under quota initially
                        company_name = place.get("name")
                        
                        # Use a placeholder email since Maps API doesn't always provide one directly
                        # In production, use Hunter.io or scrape the website from place details
                        email = f"contact@{company_name.lower().replace(' ', '')}.com"
                        
                        # Check deduplication
                        existing = supabase.table("leads").select("id").eq("email", email).execute()
                        if not existing.data:
                            # Insert
                            supabase.table("leads").insert({
                                "company_name": company_name,
                                "email": email,
                                "industry": query,
                                "source": "google_maps",
                                "status": "new",
                                "score": 0,
                                "rag_context": f"Industry: {query}, Location: {loc}"
                            }).execute()
                            logger.info(f"Inserted lead: {company_name}")
            except Exception as e:
                logger.error(f"Error fetching leads for {query} in {loc}: {e}")
