# pqc-migration-helper
- **Role**: Counter Skill (Hardening & Quantum Transition)
- **Input Scope**: Cryptographic infrastructure, current RSA/ECC key stores, TLS/SSH configurations.
- **Checks/Rules**:
  - Inventory classical cryptographic assets exposed to "Harvest Now, Decrypt Later" (HNDL) attacks.
  - Plan migration path to hybrid-quantum algorithms (ML-KEM/ML-DSA).
  - Validate PQC readiness and hybrid protocol negotiation in TLS/SSH tunnels.
- **Output Contract**: PQC migration roadmap, HNDL risk assessment, and cryptographic agility report.
- **AEGIS Guardrail**: /unlock_owner check required to modify PQC migration strategy. Absolute automated secret scrubbing of PQC keys.
