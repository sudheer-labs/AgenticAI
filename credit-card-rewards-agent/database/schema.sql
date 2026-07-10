-- CREATE EXTENSION IF NOT EXISTS vector;

-- CREATE TABLE card_documents (
--     document_id UUID PRIMARY KEY,
--     card_name VARCHAR(100),
--     issuer VARCHAR(100),
--     document_type VARCHAR(100),
--     effective_date DATE,
--     source_url TEXT,
--     uploaded_at TIMESTAMP DEFAULT NOW()
-- );

-- CREATE TABLE document_chunks (
--     chunk_id UUID PRIMARY KEY,
--      document_id UUID REFERENCES card_documents(document_id) ON DELETE CASCADE,
--     card_name VARCHAR(100),
--     chunk_text TEXT,
--     page_number INTEGER,
--     metadata_json JSONB,
--     embedding VECTOR(3072)
-- );

CREATE TABLE reward_rules (
    rule_id UUID PRIMARY KEY,
    card_name VARCHAR(100),
    spend_category VARCHAR(100),
    reward_type VARCHAR(100),
    reward_rate NUMERIC,
    reward_unit VARCHAR(50),
    monthly_cap NUMERIC,
    annual_cap NUMERIC,
    exclusion_flag BOOLEAN,
    milestone_condition TEXT,
    source_chunk_id UUID,
    confidence_score NUMERIC
);

CREATE TABLE transfer_partners (
    partner_id UUID PRIMARY KEY,
    card_name VARCHAR(100),
    partner_name VARCHAR(100),
    partner_type VARCHAR(50),
    transfer_ratio VARCHAR(50),
    minimum_points INTEGER,
    maximum_points INTEGER,
    effective_date DATE,
    source_chunk_id UUID
);

CREATE TABLE user_profiles (
    user_id UUID PRIMARY KEY,
    cards_owned JSONB,
    preferred_reward_type VARCHAR(100),
    point_valuation NUMERIC,
    monthly_spend_pattern JSONB,
    preferred_partners JSONB,
    conversation_summary TEXT
);