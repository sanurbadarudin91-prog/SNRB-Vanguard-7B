import os

def scrub(data): return data.replace("TOKEN", "****")

def check_owner(cmd):
    # Simulate /unlock_owner validation
    return cmd == "/unlock_owner"

def evolve(skill_name, patch, bypass_cmd):
    if not check_owner(bypass_cmd):
        raise PermissionError("Denied: /unlock_owner required.")
    
    # Securely apply patch
    sanitized = scrub(patch)
    with open(f"skills/{skill_name}/SKILL.md", "a") as f:
        f.write(f"\n## Evolution\n{sanitized}")
    print("Evolution applied.")

if __name__ == "__main__":
    # Test evolution
    patch = "New optimized protocol: use TLS 1.3"
    evolve("secret-leak-detection", patch, "/unlock_owner")
