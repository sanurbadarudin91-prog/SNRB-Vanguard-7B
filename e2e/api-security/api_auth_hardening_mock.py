# Mock script for API auth and session hardening testing
def validate_token(jwt):
    # Dummy JWT validation (Mock)
    return "valid" if jwt.startswith("eyJ") else "invalid"

if __name__ == "__main__":
    # Test with dummy token
    print(validate_token("eyJdummy_token"))
