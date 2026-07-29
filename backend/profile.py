import json
import os

PROFILE_FILE = "memory/profile.json"

DEFAULT_PROFILE = {
    "name": "",
    "college": "",
    "goal": "",
    "favorite_color": "",
    "favorite_movie": "",
    "hobbies": [],
    "birthday": "",
    "relationship_status": ""
}


def load_profile():
    """
    Load the user's profile.
    """

    if not os.path.exists(PROFILE_FILE):
        return DEFAULT_PROFILE.copy()

    try:

        with open(
            PROFILE_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            profile = json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):

        profile = {}

    # Fill missing fields
    for key, value in DEFAULT_PROFILE.items():

        profile.setdefault(key, value)

    return profile


def save_profile(profile):
    """
    Save profile to disk.
    """

    with open(
        PROFILE_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            profile,
            file,
            indent=4,
            ensure_ascii=False
        )


def update_profile(field, value):
    """
    Update a single profile field.
    """

    if field not in DEFAULT_PROFILE:
        return

    profile = load_profile()

    profile[field] = value

    save_profile(profile)


def get_profile():
    """
    Return the current user profile.
    """

    return load_profile()


def reset_profile():
    """
    Reset profile to default values.
    """

    save_profile(DEFAULT_PROFILE.copy())