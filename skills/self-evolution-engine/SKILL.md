# Self-Evolution Engine
## Purpose
Controlled autonomous evaluation and skill updates.
## Protocols
1. **Analyze**: Parse `evals/` logs to detect skill failure/sub-optimization.
2. **Synthesize**: Create new draft skill patch in `drafts/`.
3. **Validate**: Run tests in `e2e/agent-security/` to ensure syntax/security.
4. **Deploy**: Move from `drafts/` to `skills/` ONLY after `/unlock_owner` validation.
## AEGIS Guardrails
- **Secret Scrubbing**: `scrub_secrets()` run on all generated patches.
- **Critical Validation**: `/unlock_owner` check MANDATORY for deployment.
- **Anti-Weakening**: Prohibit changes to existing `SKILL.md` without admin review.
- **Self-Evolution**: Controlled evolution in `drafts/` only.
