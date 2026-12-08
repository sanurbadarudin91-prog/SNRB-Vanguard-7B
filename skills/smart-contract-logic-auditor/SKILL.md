# smart-contract-logic-auditor
- **Role**: Audit (Probing/Attack)
- **Input Scope**: Solidity/Vyper source code, contract ABI, deployment scripts.
- **Checks/Rules**: 
  - Scan for reentrancy vulnerabilities.
  - Audit access control logic (e.g., onlyOwner, multisig checks).
  - Detect arithmetic overflow/underflow or oracle manipulation paths.
- **Output Contract**: Logic vulnerability report, risk severity (Critical/High), and recommended invariant fixes.
- **AEGIS Guardrail**: /unlock_owner check required to modify contract audit targets. Secret Scrubbing enabled. Mandatory 3-day token rotation for deployer accounts.
