# Cryptography Key Hygiene
## Purpose
Secure key lifecycle (generation, storage, rotation) per NIST/ASVS standards.
## Protocols
1. **Key Generation**: Use strong CSPRNG; enforce min key strengths (e.g., RSA 3072+, AES 256).
2. **Storage**: HSM/Vault only. No raw keys in env/logs.
3. **Rotation**: Absolute mandate: rotate all active keys every 3 days.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute automated scrubbing of all cryptographic keys.
- **Critical Validation**: /unlock_owner check required to access or rotate keys.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
