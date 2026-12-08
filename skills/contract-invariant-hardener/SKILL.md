# contract-invariant-hardener
- **Role**: Counter Skill (Hardening)
- **Input Scope**: Solidity/Vyper source code, transaction state, invariant definitions.
- **Checks/Rules**:
  - Enforce critical business logic invariants (e.g., total supply, access control).
  - Implement reentrancy guards at the compiler/runtime level.
  - Apply formal verification constraints to contract transitions.
- **Output Contract**: Hardened contract code, invariant proof report, and deployment readiness status.
- **AEGIS Guardrail**: /unlock_owner check required for invariant modification. Secret Scrubbing enabled for contract deployment secrets.
