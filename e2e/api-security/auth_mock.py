# Mock script for Object and Function Authorization testing
def check_access(user_role, object_id, action):
    # Dummy authorization logic
    if user_role == "ADMIN":
        return True
    if action == "READ" and user_id_matches(object_id):
        return True
    return False

def user_id_matches(object_id):
    # Dummy owner check
    return True

if __name__ == "__main__":
    assert check_access("USER", "OBJ-123", "READ")
    print("Authorization mock test passed.")
