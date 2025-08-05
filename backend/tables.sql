CREATE SCHEMA IF NOT EXISTS demo;
-- Company type enum with all values including CUSTOMERS_CLIENT
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'company_type_enum') THEN
        CREATE TYPE company_type_enum AS ENUM ('CUSTOMER', 'SIMPLI', 'PARTNER', 'CUSTOMERS_CLIENT');
    END IF;
END$$;

-- Companies Table
CREATE TABLE demo.companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    max_users INTEGER NOT NULL,
    company_type company_type_enum DEFAULT 'CUSTOMER',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Company Domains Table
CREATE TABLE demo.company_domains (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES demo.companies(id) ON DELETE CASCADE,
    domain VARCHAR UNIQUE NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- User type enum
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'user_type_enum') THEN
        CREATE TYPE user_type_enum AS ENUM ('EMPLOYEE', 'CUSTOMER');
    END IF;
END$$;

-- Users Table with all enhancements
CREATE TABLE demo.users (
    id SERIAL PRIMARY KEY,
    email VARCHAR UNIQUE NOT NULL,
    fname VARCHAR(100),
    lname VARCHAR(100),
    username VARCHAR(100) UNIQUE,
    company_id INTEGER REFERENCES demo.companies(id) ON DELETE CASCADE,
    is_active BOOLEAN DEFAULT TRUE,
    expiry_date DATE NULL, -- NULL means never expires
    user_type user_type_enum DEFAULT 'EMPLOYEE',
    customer_reference VARCHAR(100) NULL, -- Auto-generated for customers
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Add comments and indexes for users table
COMMENT ON COLUMN demo.users.expiry_date IS 'User account expiry date. NULL means never expires';
COMMENT ON COLUMN demo.users.customer_reference IS 'Auto-generated reference for customers (e.g., DEMO-CUST-001)';

CREATE INDEX idx_users_expiry_date ON demo.users(expiry_date) WHERE expiry_date IS NOT NULL;
CREATE INDEX idx_users_type ON demo.users(user_type);
CREATE INDEX idx_users_customer_ref ON demo.users(customer_reference);
CREATE INDEX idx_users_company_id ON demo.users(company_id);
CREATE INDEX idx_users_active ON demo.users(is_active);

-- Customer-Broker Assignments (Many-to-Many between users)
CREATE TABLE demo.customer_assignments (
    id SERIAL PRIMARY KEY,
    customer_user_id INTEGER REFERENCES demo.users(id) ON DELETE CASCADE,
    broker_user_id INTEGER REFERENCES demo.users(id) ON DELETE CASCADE,
    assignment_type VARCHAR(50) DEFAULT 'PRIMARY', -- PRIMARY, SECONDARY, BACKUP
    assigned_date TIMESTAMPTZ DEFAULT NOW(),
    assigned_by INTEGER REFERENCES demo.users(id) ON DELETE SET NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(customer_user_id, broker_user_id, assignment_type)
);

-- Indexes for customer assignments
CREATE INDEX idx_customer_assignments_customer ON demo.customer_assignments(customer_user_id);
CREATE INDEX idx_customer_assignments_broker ON demo.customer_assignments(broker_user_id);
CREATE INDEX idx_customer_assignments_active ON demo.customer_assignments(is_active);
CREATE INDEX idx_customer_assignments_type ON demo.customer_assignments(assignment_type);


-- Roles Table
CREATE TABLE demo.roles (
    id SERIAL PRIMARY KEY,
    role_name VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- User Roles Mapping Table
CREATE TABLE demo.user_roles (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES demo.users(id) ON DELETE CASCADE,
    role_id INTEGER REFERENCES demo.roles(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(user_id, role_id)
);

CREATE INDEX idx_user_roles_user_id ON demo.user_roles(user_id);
CREATE INDEX idx_user_roles_role_id ON demo.user_roles(role_id);

-- Usage Tracking Tables
CREATE TABLE demo.user_usage (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES demo.users(id) ON DELETE CASCADE,
    used_credits INTEGER DEFAULT 0,
    total_credits INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE demo.user_usage_details (
    id SERIAL PRIMARY KEY,
    user_usage_id INTEGER REFERENCES demo.user_usage(id) ON DELETE CASCADE,
    session_id VARCHAR NOT NULL,
    message_id VARCHAR NOT NULL,
    used_credits INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE demo.company_usage (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES demo.companies(id) ON DELETE CASCADE,
    used_credits INTEGER DEFAULT 0,  -- Sum of user usage
    total_credits INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for usage tables
CREATE INDEX idx_user_usage_user_id ON demo.user_usage(user_id);
CREATE INDEX idx_user_usage_details_usage_id ON demo.user_usage_details(user_usage_id);
CREATE INDEX idx_user_usage_details_session ON demo.user_usage_details(session_id);
CREATE INDEX idx_company_usage_company_id ON demo.company_usage(company_id);

-- Document type enum for future extensions
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'document_type_enum') THEN
        CREATE TYPE document_type_enum AS ENUM ('policy', 'kyc', 'factfind');
    END IF;
END$$;



-- Applications table for multi-service access
CREATE TABLE demo.applications (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,  -- e.g., "PolicyAgent", "KnowledgeAgent"
    code VARCHAR(50) UNIQUE NOT NULL,   -- e.g., "PA", "KA"
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Company Application Subscriptions
CREATE TABLE demo.company_subscriptions (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES demo.companies(id) ON DELETE CASCADE,
    application_id INTEGER REFERENCES demo.applications(id) ON DELETE CASCADE,
    subscription_start_date TIMESTAMPTZ NOT NULL,
    subscription_end_date TIMESTAMPTZ,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(company_id, application_id)
);

-- User Application Access
CREATE TABLE demo.user_application_access (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES demo.users(id) ON DELETE CASCADE,
    application_id INTEGER REFERENCES demo.applications(id) ON DELETE CASCADE,
    company_subscription_id INTEGER REFERENCES demo.company_subscriptions(id) ON DELETE CASCADE,
    granted_by INTEGER REFERENCES demo.users(id),
    granted_at TIMESTAMPTZ DEFAULT NOW(),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(user_id, application_id)
);


CREATE INDEX idx_applications_code ON demo.applications(code);
CREATE INDEX idx_applications_active ON demo.applications(is_active);
CREATE INDEX idx_company_subscriptions_company ON demo.company_subscriptions(company_id);
CREATE INDEX idx_company_subscriptions_app ON demo.company_subscriptions(application_id);
CREATE INDEX idx_company_subscriptions_active ON demo.company_subscriptions(is_active);
CREATE INDEX idx_company_subscriptions_dates ON demo.company_subscriptions(subscription_start_date, subscription_end_date);
CREATE INDEX idx_user_app_access_user_id ON demo.user_application_access(user_id);
CREATE INDEX idx_user_app_access_app_id ON demo.user_application_access(application_id);
CREATE INDEX idx_user_app_access_active ON demo.user_application_access(is_active);

