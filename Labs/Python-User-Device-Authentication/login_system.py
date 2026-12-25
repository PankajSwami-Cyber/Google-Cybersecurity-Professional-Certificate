"""Basic user and assigned-device verification demo.

Educational example for practicing Python lists, indexing, conditionals,
and functions. This is not a production authentication system.
"""

# Approved usernames and their corresponding device IDs.
# The two lists are synchronized: matching entries share the same index.
approved_users = [
    "elarson",
    "bmoreno",
    "sgilmore",
    "eraab",
    "gesparza",
]

approved_devices = [
    "8rp2k75",
    "hl0s5o1",
    "4n482ts",
    "a307vir",
    "3rcv4w6",
]


def login(username: str, device_id: str) -> bool:
    """Check whether a user is approved and has their assigned device.

    Args:
        username: Username entered by the user.
        device_id: Device ID presented by the user.

    Returns:
        True when both the username and assigned device match; otherwise False.
    """
    if username not in approved_users:
        print(f"The username {username} is not approved to access the system.")
        return False

    print(f"The user {username} is approved to access the system.")

    user_index = approved_users.index(username)
    assigned_device = approved_devices[user_index]

    if device_id == assigned_device:
        print(f"{device_id} is the assigned device for {username}.")
        return True

    print(f"{device_id} is not their assigned device.")
    return False


if __name__ == "__main__":
    # Try the three scenarios: valid credentials, incorrect device, and
    # username that is not on the approved list.
    print("Test 1: Approved user with the correct device")
    login("sgilmore", "4n482ts")

    print("\nTest 2: Approved user with an incorrect device")
    login("sgilmore", "wrong123")

    print("\nTest 3: Unapproved username")
    login("unknown_user", "123456")
