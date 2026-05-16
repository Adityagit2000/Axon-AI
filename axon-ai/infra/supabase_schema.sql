-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Leads table
CREATE TABLE leads (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    company_name TEXT NOT NULL,
    contact_name TEXT,
    email TEXT UNIQUE NOT NULL,
    industry TEXT,
    size TEXT,
    source TEXT,
    status TEXT DEFAULT 'new', -- new, contacted, qualified, cold, pending_setup, client
    score INTEGER DEFAULT 0,
    rag_context TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Clients table
CREATE TABLE clients (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lead_id UUID REFERENCES leads(id),
    company_name TEXT NOT NULL,
    service_type TEXT NOT NULL,
    monthly_mrr DECIMAL(10, 2) NOT NULL,
    status TEXT DEFAULT 'pending_setup', -- pending_setup, active, churned
    payment_status TEXT DEFAULT 'paid_setup',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Outreach Log table
CREATE TABLE outreach_log (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lead_id UUID REFERENCES leads(id),
    email_thread_id TEXT,
    sent_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    subject TEXT,
    body TEXT,
    status TEXT DEFAULT 'sent'
);

-- Deliverables table
CREATE TABLE deliverables (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    client_id UUID REFERENCES clients(id),
    service_type TEXT,
    credentials JSONB,
    dashboard_url TEXT,
    status TEXT DEFAULT 'delivered',
    delivered_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- RAG Knowledge Base (pgvector)
CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content TEXT NOT NULL,
    metadata JSONB,
    embedding vector(3072) -- Adjust dimensions based on your embedding model (e.g. 3072 for mistral or local llama, often 384 or 768 for all-MiniLM)
);

-- Enable Realtime for dashboard activity feed
alter publication supabase_realtime add table leads;
alter publication supabase_realtime add table clients;
alter publication supabase_realtime add table outreach_log;

-- Update trigger for updated_at
CREATE OR REPLACE FUNCTION update_modified_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_leads_modtime
    BEFORE UPDATE ON leads
    FOR EACH ROW
    EXECUTE FUNCTION update_modified_column();

CREATE TRIGGER update_clients_modtime
    BEFORE UPDATE ON clients
    FOR EACH ROW
    EXECUTE FUNCTION update_modified_column();
