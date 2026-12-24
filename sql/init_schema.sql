CREATE TABLE IF NOT EXISTS invoices (
    invoice_id TEXT PRIMARY KEY CHECK (length(invoice_id) >= 1),
    vendor_name TEXT NOT NULL CHECK (length(vendor_name) >=1),
    currency TEXT NOT NULL CHECK (length(currency) = 3),
    subtotal NUMERIC(12, 2) NOT NULL CHECK (subtotal > 0),
    tax_amount NUMERIC(12, 2) NOT NULL CHECK (tax_amount >= 0),
    total_amount NUMERIC(12, 2) NOT NULL CHECK (total_amount > 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
