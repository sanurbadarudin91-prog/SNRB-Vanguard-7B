# Secret Leak Detection
## Purpose
Prevent hardcoded secrets using scanning (Gitleaks/TruffleHog).
## Protocols
1. **Scanning**: Enforce pre-commit hooks + CI pipeline scans.
2. **Detection**: Block commits with high-entropy keys/known patterns.
3. **Remediation**: Immediate invalidation/rotation upon detection.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all detected secrets.
- **Critical Validation**: /unlock_owner check required to bypass scan failures.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
