# Mock script for secret and log security testing
def detect_secret(content):
    # Dummy secret detection (Mock)
    return "API_KEY" in content

def scrub_pii(content):
    # Dummy PII redaction (Mock)
    return content.replace("USER_DATA", "[REDACTED]")

if __name__ == "__main__":
    assert detect_secret("Some content with API_KEY")
    assert scrub_pii("Data: USER_DATA") == "Data: [REDACTED]"
    print("Security mock test passed.")
