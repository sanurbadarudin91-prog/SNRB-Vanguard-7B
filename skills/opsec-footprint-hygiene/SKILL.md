---
name: opsec-footprint-hygiene
description: Methodologies for reducing attack surface, sanitizing public metadata, and system hardening to maintain operational security.
domain: cybersecurity
subdomain: opsec
version: '1.0'
---
# OpSec Footprint Hygiene
## Overview
Minimize your digital footprint to reduce attack surface and prevent information disclosure.
## Workflow
1. **Audit**: Systematically identify unnecessary services, ports, and exposed metadata.
2. **Sanitize**: Strip file metadata (EXIF/headers) and scrub sensitive data from logs.
3. **Harden**: Implement least-privilege configurations and disable non-essential protocols.
## Security Rules
- **Secret Scrubbing**: All logs/outputs MUST be filtered for secrets/PII (No-Leak).
- **Owner Gate**: Sensitive configuration changes require /unlock_owner validation context.
- **Anti-Self-Weakening**: Prohibit modifications that lower security baselines.
- **Controlled Self-Evolution**: System hardening updates must be validated in CI/CD.
