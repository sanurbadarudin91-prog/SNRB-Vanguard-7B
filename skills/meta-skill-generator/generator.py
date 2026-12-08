import os

def create_new_skill(skill_name, purpose, protocols):
    skill_dir = f"skills/{skill_name}"
    if not os.path.exists(skill_dir):
        os.makedirs(skill_dir)
    
    skill_content = f"""# {skill_name}
## Purpose
{purpose}
## Protocols
{protocols}
## AEGIS Guardrails (Mandatory)
- **Secret Scrubbing**: Absolute automated scrubbing.
- **Critical Validation**: /unlock_owner check required for actions.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
"""
    with open(f"{skill_dir}/SKILL.md", "w") as f:
        f.write(skill_content)
    print(f"Skill {skill_name} created successfully with AEGIS guardrails.")

if __name__ == "__main__":
    # Example usage:
    # create_new_skill("test-skill", "Testing purpose", "1. Do X\n2. Do Y")
    pass
