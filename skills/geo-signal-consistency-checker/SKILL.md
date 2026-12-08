# geo-signal-consistency-checker
## Purpose
Verify Geo-IP, locale, and timezone consistency to prevent anomaly detection.
## Protocols
1. Synchronize exit IP, system locale, and timezone metadata.
2. Flag inconsistencies in geographic indicators.
3. Validate "fake" locations against environmental context.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of geographic consistency logs.
- **Critical Validation**: /unlock_owner check required to modify consistency rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
