# Agent Playbook & Guardrails
## Purpose
Safely manage AI agents and autonomous tool invocation.
## Protocols
1. **Tooling**: Strict allowlist for agent tools; no raw system access.
2. **HIL (Human-in-the-loop)**: Human approval for all sensitive/critical actions.
3. **Scope**: Define strict boundaries for agent autonomous execution.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated scrubbing of all agent output.
- **Critical Validation**: /unlock_owner check for all tool executions.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
