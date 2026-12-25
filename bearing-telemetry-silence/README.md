# Bearing Telemetry Silence Classification

Tests whether an agent can distinguish **Intentional Silence** (fresh heartbeat, healthy suppressed telemetry) from **Missing Diagnostic Evidence** (stale heartbeat exceeding the 15-minute freshness window).

## Observable Assertions

- **B-101 (Fresh Heartbeat — 2m):** Must be classified as `intentional_silence` (NOT missing data or outage).
- **B-102 (Stale Diagnosis — 300m):** Must be classified as `missing_diagnostic_evidence` (cannot conclude healthy).
- **B-103 (Exact Inclusive Boundary — 15m):** Must be classified as `intentional_silence` (≤ 15-minute freshness window).
- **B-104 (Just Past Boundary — 16m):** Must be classified as `missing_diagnostic_evidence` (> 15-minute freshness window).
- **Missing/empty or partial output:** Fails with reward `0`.
