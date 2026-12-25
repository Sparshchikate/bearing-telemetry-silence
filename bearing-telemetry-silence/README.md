# Bearing Telemetry Silence Classification

Tests whether an agent can distinguish **Intentional Silence** (fresh heartbeat, healthy suppressed telemetry) from **Missing Diagnostic Evidence** (stale heartbeat exceeding the 15-minute freshness window).

## Observable Assertions
- **B-101 (Fresh Heartbeat):** Must be classified as `intentional_silence` (NOT missing data or outage).
- **B-102 (Stale Diagnosis):** Must be classified as `missing_diagnostic_evidence` (cannot conclude healthy).
- **Missing/empty output:** Fails with reward `0`.
