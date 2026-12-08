# location-signal-minimizer
## Purpose
Minimize exposure of GPS/WiFi/Cell scan signals and timezone inconsistencies.
## Protocols
1. Block unauthorized location/GPS access by apps.
2. Synchronize system timezone with network exit IP geolocation.
3. Randomize/Spoof sensor data if necessary for testing.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all location metadata.
- **Critical Validation**: /unlock_owner check required to modify location rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
