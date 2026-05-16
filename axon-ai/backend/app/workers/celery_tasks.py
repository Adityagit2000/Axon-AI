from celery import Celery
from celery.schedules import crontab
from app.config import settings
import logging

# Initialize Celery
celery = Celery(
    "axon_tasks",
    broker=settings.redis_url,
    backend=settings.redis_url
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=True,
)

logger = logging.getLogger(__name__)

# --- Periodic Tasks Routing ---

@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Daily at 9:00 AM IST
    sender.add_periodic_task(
        crontab(hour=9, minute=0),
        fetch_leads_task.s(),
        name='fetch_daily_leads'
    )
    
    # Every 2 hours check for replies
    sender.add_periodic_task(
        crontab(minute=0, hour='*/2'),
        check_replies_task.s(),
        name='check_gmail_replies'
    )
    
    # Monthly retention check (e.g., 1st day of month at 10 AM)
    sender.add_periodic_task(
        crontab(day_of_month='1', hour=10, minute=0),
        monthly_retention_task.s(),
        name='monthly_retention_checks'
    )

# --- Task Definitions ---

@celery.task(bind=True, max_retries=3)
def fetch_leads_task(self):
    """
    Calls Google Maps Places API to scrape new leads.
    """
    logger.info("Starting fetch_leads_task...")
    try:
        # Import dynamically to avoid circular dependencies
        from app.agents.lead_gen import fetch_new_leads
        fetch_new_leads()
        return {"status": "success"}
    except Exception as exc:
        logger.error(f"Error in fetch_leads_task: {exc}")
        raise self.retry(exc=exc, countdown=60 * 5) # Retry in 5 minutes

@celery.task(bind=True, max_retries=3)
def check_replies_task(self):
    """
    Checks Gmail for unread replies and triggers qualification.
    """
    logger.info("Starting check_replies_task...")
    try:
        from app.agents.qualify import process_unread_replies
        process_unread_replies()
        return {"status": "success"}
    except Exception as exc:
        logger.error(f"Error in check_replies_task: {exc}")
        raise self.retry(exc=exc, countdown=60)

@celery.task(bind=True, max_retries=3)
def monthly_retention_task(self):
    """
    Iterates over active clients for usage reporting and upsell.
    """
    logger.info("Starting monthly_retention_task...")
    try:
        from app.agents.retain import process_monthly_retention
        process_monthly_retention()
        return {"status": "success"}
    except Exception as exc:
        logger.error(f"Error in monthly_retention_task: {exc}")
        raise self.retry(exc=exc, countdown=60 * 60) # Retry in 1 hour
