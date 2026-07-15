import json
import os

PROFILE_FILE = "memory/profile.json"


def load_profile():
    """Load the user's profile from JSON."""
    if not os.path.exists(PROFILE_FILE):
        return {}

    with open(PROFILE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_profile(profile):
    """Save the user's profile to JSON."""
    with open(PROFILE_FILE, "w", encoding="utf-8") as file:
        json.dump(profile, file, indent=4)


def update_profile(field, value):
    """Update one field in the profile."""
    profile = load_profile()

    profile[field] = value

    save_profile(profile)


def get_profile():
    """Return the current profile."""
    return load_profile()