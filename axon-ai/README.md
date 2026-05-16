# AXON AI - Fully Autonomous Revenue System

AXON AI is a complete, production-ready agentic AI system that automatically finds B2B clients, sells AI services, delivers work, and collects recurring payments with **zero daily human intervention** and **zero monthly stack costs**.

## Technology Stack
- **LLM**: Ollama + Llama 3.2 3B (Self-hosted on Oracle Cloud VM)
- **Backend**: FastAPI + LangGraph + Celery
- **Database/Auth**: Supabase (Free tier)
- **Task Queue**: Upstash Redis (Free tier)
- **Frontend**: Next.js (Vercel Free tier)
- **External APIs**: Google Maps Places API (Free $200 credit), Gmail API (Free), Razorpay (2% fee per transaction paid by client).

## Deployment Instructions

### 1. Free Accounts Setup
Sign up for the following free tiers:
- Oracle Cloud (Always Free VM)
- Supabase
- Railway
- Vercel
- Upstash Redis
- Google Cloud Platform (Maps API, Gmail API)
- Razorpay
- Calendly

### 2. Oracle Cloud VM (LLM Host)
1. Provision an Ubuntu VM (Ampere A1 Compute, 4 ARM cores, 24GB RAM).
2. SSH into the VM and install Ollama:
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```
3. Pull the required models:
   ```bash
   ollama run llama3.2:3b
   ollama pull nomic-embed-text # For embeddings if needed
   ```
4. Expose Ollama to the network:
   Edit the systemd service to listen on `0.0.0.0:11434` and open port `11434` on your Oracle Cloud Security List.
   Keep track of your VM's public IP.

### 3. Database Setup (Supabase)
1. Create a new Supabase project.
2. Go to the SQL Editor and run the contents of `infra/supabase_schema.sql`.
3. Note your `SUPABASE_URL` and `SUPABASE_SERVICE_KEY`.

### 4. Backend Deployment (Railway)
1. Create a new Railway project and link this GitHub repository.
2. Configure the source directory to `axon-ai/backend`.
3. Add the following environment variables in Railway:
   - `SUPABASE_URL`
   - `SUPABASE_KEY`
   - `REDIS_URL` (From Upstash)
   - `OLLAMA_BASE_URL` (e.g., `http://<ORACLE_VM_IP>:11434`)
   - `GOOGLE_MAPS_API_KEY`
   - `RAZORPAY_KEY_ID`
   - `RAZORPAY_KEY_SECRET`
   - `CALENDLY_WEBHOOK_SECRET`
4. The application will build via the provided Dockerfile.
5. Create two additional Railway services for Celery (using the same repo):
   - **Celery Worker** Custom Start Command: `celery -A app.workers.celery_tasks.celery worker --loglevel=info`
   - **Celery Beat** Custom Start Command: `celery -A app.workers.celery_tasks.celery beat --loglevel=info`

### 5. Frontend Deployment (Vercel)
1. Import the `axon-ai/frontend/nextjs-dashboard` directory into Vercel.
2. Set the following environment variables:
   - `NEXT_PUBLIC_SUPABASE_URL`
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY`
   - `NEXT_PUBLIC_API_URL` (Your Railway backend URL)
3. Deploy!

### 6. Gmail API Setup
1. In Google Cloud Console, enable Gmail API.
2. Create Desktop Application credentials.
3. Download `credentials.json` and run a local script to generate `token.json` (OAuth flow).
4. Place `credentials.json` and `token.json` securely, or load them via environment variables in production.

### 7. Webhook Configuration
1. In Calendly, configure a webhook pointing to `https://<YOUR_RAILWAY_URL>/api/webhooks/calendly`.
2. In Razorpay, configure a webhook pointing to `https://<YOUR_RAILWAY_URL>/api/webhooks/razorpay` (Events: `payment.captured`, `payment.failed`).

## Running Locally

To run locally for testing:

1. Start Ollama locally: `ollama serve`
2. Start Redis: `redis-server`
3. Backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
4. Frontend:
   ```bash
   cd frontend/nextjs-dashboard
   npm install
   npm run dev
   ```
5. Celery:
   ```bash
   celery -A app.workers.celery_tasks.celery worker --loglevel=info
   ```
