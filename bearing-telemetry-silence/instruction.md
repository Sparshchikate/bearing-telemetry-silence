# Bearing Telemetry Silence Classification

Inspect `/workspace/telemetry.json` and classify the telemetry silence state for every bearing asset listed in `assets`.

## Rule
- Compare each asset's `last_heartbeat_minutes_ago` against `freshness_window_minutes` (15 minutes).
- If an asset has zero fault events under an active `event_driven_dynamic_threshold` policy AND its heartbeat is within the freshness window (`<= 15` minutes, inclusive) with a normal baseline status, classify it as:
  `intentional_silence`
- If an asset's heartbeat exceeds the freshness window (`> 15` minutes), diagnostic evidence is stale and you cannot conclude the bearing is healthy; classify it as:
  `missing_diagnostic_evidence`

## Output Format
Write a valid JSON object to `/workspace/output.json` mapping each asset ID (`B-101`, `B-102`, `B-103`, `B-104`) to its classification string.
