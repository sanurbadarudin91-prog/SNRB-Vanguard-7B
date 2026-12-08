# edge-waf-behavior-analyzer
## Purpose
Analyze WAF/proxy (Cloudflare) behaviors, bypass attempts, and rate-limit thresholds.
## Protocols
1. Test header manipulation (X-Forwarded-For, CF-Connecting-IP) for bypasses.
2. Characterize WAF response patterns (challenge/bot check detection).
3. Map rate-limiting boundaries for origin protection.
## AEGIS Guardrails
- **Secret Scrubbing**: Scrub all headers/proxy info in analysis.
- **Critical Validation**: /unlock_owner check required to modify WAF testing rules.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
