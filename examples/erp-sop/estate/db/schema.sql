CREATE TABLE vendors (
 vendor_id TEXT PRIMARY KEY, legal_name TEXT NOT NULL, currency TEXT NOT NULL,
 payment_terms_days INTEGER NOT NULL, commodity TEXT NOT NULL
);
CREATE TABLE cost_centers (
 center_id TEXT PRIMARY KEY, description TEXT NOT NULL, plant TEXT NOT NULL
);
CREATE TABLE purchase_orders (
 po_id TEXT PRIMARY KEY, vendor_id TEXT NOT NULL REFERENCES vendors, center_id TEXT NOT NULL REFERENCES cost_centers,
 ordered_on TEXT NOT NULL, currency TEXT NOT NULL, net_minor INTEGER NOT NULL, usd_minor INTEGER NOT NULL
);
CREATE TABLE po_lines (
 po_id TEXT REFERENCES purchase_orders, line_no INTEGER, sku TEXT NOT NULL, description TEXT NOT NULL,
 ordered_qty INTEGER NOT NULL, unit_minor INTEGER NOT NULL, uom TEXT NOT NULL, PRIMARY KEY(po_id,line_no)
);
CREATE TABLE goods_receipts (
 receipt_id TEXT PRIMARY KEY, po_id TEXT NOT NULL, line_no INTEGER NOT NULL, received_on TEXT NOT NULL,
 received_qty INTEGER NOT NULL, location TEXT NOT NULL, delivery_note TEXT NOT NULL,
 FOREIGN KEY(po_id,line_no) REFERENCES po_lines
);
CREATE TABLE invoices (
 invoice_id TEXT PRIMARY KEY, vendor_id TEXT NOT NULL REFERENCES vendors, po_id TEXT NOT NULL REFERENCES purchase_orders,
 issued_on TEXT NOT NULL, due_on TEXT NOT NULL, currency TEXT NOT NULL, net_minor INTEGER NOT NULL,
 tax_minor INTEGER NOT NULL, gross_minor INTEGER NOT NULL, status TEXT NOT NULL, reason TEXT NOT NULL
);
CREATE TABLE payments (
 payment_id TEXT PRIMARY KEY, invoice_id TEXT UNIQUE NOT NULL REFERENCES invoices, settled_on TEXT NOT NULL,
 currency TEXT NOT NULL, amount_minor INTEGER NOT NULL, run_ref TEXT NOT NULL
);
CREATE TABLE gl_entries (
 entry_id TEXT PRIMARY KEY, journal_id TEXT NOT NULL, invoice_id TEXT NOT NULL REFERENCES invoices, account TEXT NOT NULL,
 center_id TEXT NOT NULL REFERENCES cost_centers, posted_on TEXT NOT NULL, currency TEXT NOT NULL, signed_minor INTEGER NOT NULL
);
CREATE TABLE approvals (
 po_id TEXT REFERENCES purchase_orders, sequence_no INTEGER, approver_role TEXT NOT NULL, decision TEXT NOT NULL,
 decided_on TEXT NOT NULL, PRIMARY KEY(po_id,sequence_no)
);
CREATE VIEW v_match_exceptions AS
 SELECT i.invoice_id,i.vendor_id,i.po_id,i.issued_on,i.reason,i.currency,i.gross_minor
 FROM invoices i WHERE i.status='hold' AND i.reason='MATCH-FAIL';
