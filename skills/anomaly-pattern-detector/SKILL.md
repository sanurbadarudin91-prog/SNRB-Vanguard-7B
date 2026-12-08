# anomaly-pattern-detector
## Purpose
Identify access, session, and configuration deviations from established behavioral baselines.
## Protocols
1. Establish behavioral baseline for users/services.
2. Flag deviations in access time, location, volume, and session behavior.
3. Trigger immediate investigation workflow on significant anomalies.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all anomaly event data.
- **Critical Validation**: /unlock_owner check required to modify detection rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
