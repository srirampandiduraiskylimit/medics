CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- =========================================================
-- CLINICS
-- =========================================================

CREATE TABLE clinics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    clinic_code VARCHAR(50) UNIQUE NOT NULL,

    clinic_name VARCHAR(255) NOT NULL,

    clinic_type VARCHAR(100),

    registration_number VARCHAR(100),

    gst_number VARCHAR(100),

    email VARCHAR(255),

    mobile VARCHAR(20),

    alternate_mobile VARCHAR(20),

    address_line1 TEXT,

    address_line2 TEXT,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    pincode VARCHAR(20),

    website VARCHAR(255),

    logo_url TEXT,

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE','DELETED')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- CLINIC BRANCHES
-- =========================================================

CREATE TABLE clinic_branches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    clinic_id UUID NOT NULL
        REFERENCES clinics(id)
        ON DELETE CASCADE,

    branch_code VARCHAR(50) UNIQUE NOT NULL,

    branch_name VARCHAR(255) NOT NULL,

    email VARCHAR(255),

    mobile VARCHAR(20),

    address_line1 TEXT,

    address_line2 TEXT,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    pincode VARCHAR(20),

    is_main_branch BOOLEAN DEFAULT FALSE,

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- DEPARTMENTS
-- =========================================================

CREATE TABLE departments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    clinic_id UUID
        REFERENCES clinics(id)
        ON DELETE CASCADE,

    department_code VARCHAR(50),

    department_name VARCHAR(255) NOT NULL,

    description TEXT,

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- STAFF
-- =========================================================

CREATE TABLE staff (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    clinic_id UUID
        REFERENCES clinics(id)
        ON DELETE CASCADE,

    branch_id UUID
        REFERENCES clinic_branches(id)
        ON DELETE SET NULL,

    department_id UUID
        REFERENCES departments(id)
        ON DELETE SET NULL,

    user_id UUID UNIQUE
        REFERENCES users(id)
        ON DELETE SET NULL,

    staff_code VARCHAR(50) UNIQUE NOT NULL,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100),

    gender VARCHAR(20)
        CHECK (gender IN ('MALE','FEMALE','OTHER')),

    dob DATE,

    mobile VARCHAR(20),

    email VARCHAR(255),

    address_line1 TEXT,

    address_line2 TEXT,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    pincode VARCHAR(20),

    designation VARCHAR(100),

    joining_date DATE,

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE','RESIGNED')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- DOCTORS
-- =========================================================

CREATE TABLE doctors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    staff_id UUID UNIQUE
        REFERENCES staff(id)
        ON DELETE CASCADE,

    department_id UUID
        REFERENCES departments(id)
        ON DELETE SET NULL,

    doctor_registration_no VARCHAR(100),

    qualification VARCHAR(255),

    specialization VARCHAR(255),

    consultation_fee NUMERIC(10,2),

    experience_years INT,

    available_from TIME,

    available_to TIME,

    signature_url TEXT,

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- NURSES
-- =========================================================

CREATE TABLE nurses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    staff_id UUID UNIQUE
        REFERENCES staff(id)
        ON DELETE CASCADE,

    department_id UUID
        REFERENCES departments(id)
        ON DELETE SET NULL,

    qualification VARCHAR(255),

    shift_type VARCHAR(100),

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =========================================================
-- PATIENTS
-- =========================================================

CREATE TABLE patients (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    clinic_id UUID
        REFERENCES clinics(id)
        ON DELETE CASCADE,

    branch_id UUID
        REFERENCES clinic_branches(id)
        ON DELETE SET NULL,

    patient_no VARCHAR(100) UNIQUE NOT NULL,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100),

    gender VARCHAR(20)
        CHECK (gender IN ('MALE','FEMALE','OTHER')),

    dob DATE,

    mobile VARCHAR(20),

    email VARCHAR(255),

    address_line1 TEXT,

    address_line2 TEXT,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    pincode VARCHAR(20),

    allergies TEXT,

    chronic_disease TEXT,

    insurance_provider VARCHAR(255),

    insurance_number VARCHAR(255),

    height_cm NUMERIC(5,2),

    weight_kg NUMERIC(5,2),

    bmi NUMERIC(5,2),

    is_deleted BOOLEAN DEFAULT FALSE,

    status VARCHAR(20) DEFAULT 'ACTIVE'
        CHECK (status IN ('ACTIVE','INACTIVE')),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);