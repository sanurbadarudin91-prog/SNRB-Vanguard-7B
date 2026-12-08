# MOCK AUDIT FOR TESTING ONLY
def mock_audit_config(config_data):
    # Dummy audit logic: checks for simple exposure
    if "root" in config_data:
        return {"status": "insecure", "issue": "potential root exposure"}
    return {"status": "secure"}
