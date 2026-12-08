---
name: smart-contract-design-patterns
description: Checklist for identifying and mitigating smart contract design flaws (Constructor names, Shadowing, Race conditions).
domain: cybersecurity
subdomain: web3-security
version: '1.0'
---
# Smart Contract Design Patterns
## Overview
Detects common design flaws that lead to contract vulnerabilities, including constructor issues, variable shadowing, and race conditions.
## Workflow
1. **Naming**: Verify constructor name matches contract name (for versions <0.4.22).
2. **Shadowing**: Check for variable shadowing in inheritance/scope.
3. **Race Condition**: Ensure operations are not vulnerable to front-running.
## Security Rules
- Use `constructor` keyword; never use functions as constructors.
- Avoid variable shadowing across inheritance.
- Implement explicit race condition protections (commit-reveal, front-running mitigation).
- All sensitive actions require /unlock_owner validation context.
- Rotate transient test credentials/tokens every 3 days.
- Prohibit modifications that lower security baseline (anti-self-weakening).
