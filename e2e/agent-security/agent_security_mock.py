# Mock script for agent security testing
def validate_tool_execution(tool_name):
    # Dummy tool validation logic
    allowed_tools = ["ls", "git_status"]
    return tool_name in allowed_tools

if __name__ == "__main__":
    assert validate_tool_execution("ls")
    print("Agent security mock test passed.")
