import os
import re

for root, dirs, files in os.walk("skills"):
    for file in files:
        if file == "SKILL.md":
            path = os.path.join(root, file)
            with open(path, "r") as f:
                content = f.read()
            
            # 1. Remove token rotation line
            content = re.sub(r"- \*\*Token Rotation\*\*:.*", "", content)
            
            # 2. Ensure /unlock_owner check is in the Critical Validation line
            if "Critical Validation" in content and "/unlock_owner" not in content:
                content = content.replace("Critical Validation**:", "Critical Validation**: /unlock_owner check required.")
            
            # Clean up extra newlines created by removal
            content = re.sub(r'\n\s*\n', '\n', content)
            
            with open(path, "w") as f:
                f.write(content)
            print(f"Updated {path}")
