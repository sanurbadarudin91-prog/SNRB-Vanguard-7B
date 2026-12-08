# secret-credential-auditor
- **Role**: Audit (Probing/Attack)
- **Input Scope**: Repository git history, config files, log output, environment variables.
- **Checks/Rules**: 
  - Detect high-entropy strings (potential secrets/API keys).
  - Audit configuration files for plaintext credentials.
  - Scan history for leaked historical secrets.
- **Output Contract**: Report of discovered secrets, risk score (Critical/High), and immediate revocation/rotation instructions.
- **AEGIS Guardrail**: /unlock_owner check required to modify scan targets. Absolute automated secret scrubbing of findings. Mandatory 3-day token rotation.
