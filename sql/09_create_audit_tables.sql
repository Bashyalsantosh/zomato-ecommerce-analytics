-- Zomato Analytics
-- Migration 09: Create data quality audit tables

BEGIN;

CREATE TABLE IF NOT EXISTS audit.audit_runs (
    audit_run_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMPTZ,
    status TEXT NOT NULL DEFAULT 'RUNNING',
    CONSTRAINT ck_audit_runs_status
        CHECK (status IN ('RUNNING', 'COMPLETED', 'FAILED'))
);

CREATE TABLE IF NOT EXISTS audit.audit_results (
    audit_result_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    audit_run_id BIGINT NOT NULL
        REFERENCES audit.audit_runs(audit_run_id),
    schema_name TEXT NOT NULL,
    table_name TEXT NOT NULL,
    check_name TEXT NOT NULL,
    records_checked BIGINT NOT NULL,
    failed_records BIGINT NOT NULL,
    status TEXT NOT NULL,
    executed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT ck_audit_results_records
        CHECK (
            records_checked >= 0
            AND failed_records >= 0
            AND failed_records <= records_checked
        ),

    CONSTRAINT ck_audit_results_status
        CHECK (status IN ('PASS', 'FAIL'))
);

COMMENT ON TABLE audit.audit_runs IS
'Stores individual data quality audit executions';

COMMENT ON TABLE audit.audit_results IS
'Stores individual validation results for each audit run';

COMMIT;
