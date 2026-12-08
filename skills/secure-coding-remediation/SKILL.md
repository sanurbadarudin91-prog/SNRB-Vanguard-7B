# Secure Coding Remediation
## Purpose
Apply actionable, secure coding fixes for identified vulnerabilities.
## Protocols
1. **Input**: Sanitization & Validation for all user-supplied data.
2. **Execution**: Use parameterized queries, avoid dangerous functions (e.g., eval).
3. **Least Privilege**: Enforce strict IAM policies for all code components.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all secrets from remediated code.
- **Critical Validation**: /unlock_owner check for all commits affecting security controls.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
