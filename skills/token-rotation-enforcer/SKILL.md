# token-rotation-enforcer
- **Role**: Counter Skill (Hardening)
- **Input Scope**: Auth token issuance/validation handlers, Vault/KMS configuration.
- **Checks/Rules**:
  - Enforce mandatory 3-day token rotation cycle.
  - Automatically invalidate expired/non-rotated tokens.
  - Audit token lifecycle logs for compliance.
- **Output Contract**: Enforcement status, rotation audit report, and compliance risk alert.
- **AEGIS Guardrail**: /unlock_owner check required to override rotation rules. Absolute automated secret/token scrubbing.
