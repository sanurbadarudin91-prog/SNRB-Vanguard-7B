# Phishing Awareness & Verification
## Purpose
Mitigate social engineering (pretexting/phishing) via high-trust validation of sensitive actions.
## Core Protocols
1. **Identity Verification**: Always verify identity via out-of-band channel before fulfilling sensitive requests.
2. **Action Validation**: Critical actions require /unlock_owner validation.
3. **Session Management**: Absolute timeout on all sensitive auth sessions; rotate token every 3 days.
4. **Anti-Phishing**: Treat all external requests as untrusted. Scrutinize urgency and unusual pretexting.
5. **Secrets**: Absolute secret scrubbing. Never expose sensitive data.
## Taxonomy (MITRE ATT&CK Context)
- **T1598**: Phishing for Information
- **T1566**: Phishing/Spearphishing
- **T1684.001**: Impersonation (e.g., posing as IT/Admin)
