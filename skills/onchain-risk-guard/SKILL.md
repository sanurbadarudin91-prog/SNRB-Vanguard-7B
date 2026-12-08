# onchain-risk-guard
- **Role**: Counter Skill (Hardening)
- **Input Scope**: On-chain transaction streams, gas prices, mempool data, contract state.
- **Checks/Rules**:
  - Filter transactions against malicious patterns (e.g., flashloan attacks).
  - Rate-limit sensitive on-chain actions.
  - Monitor contract balance/state for anomalous drain behavior.
- **Output Contract**: Transaction risk score, mitigation action taken, and anomaly forensic log.
- **AEGIS Guardrail**: /unlock_owner check required to override risk thresholds. Absolute scrubbing of on-chain keys/secrets.
