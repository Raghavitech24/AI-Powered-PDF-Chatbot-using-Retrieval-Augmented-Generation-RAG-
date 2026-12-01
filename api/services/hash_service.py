import os
import json
import hashlib

from api.config import HASH_FILE

def get_file_hash(file_path):
    """
    Generate MD5 hash for a file.
    """

    md5 = hashlib.md5()

    with open(file_path, "rb") as f:

        while True:

            chunk = f.read(4096)

            if not chunk:
                break

            md5.update(chunk)

    return md5.hexdigest()

def load_hashes():
    """
    Load stored file metadata.
    """

    if os.path.exists(HASH_FILE):

        with open(HASH_FILE, "r") as f:
            return json.load(f)

    return {}

def save_hashes(data):
    """
    Save metadata.
    """

    with open(HASH_FILE, "w") as f:

        json.dump(
            data,
            f,
            indent=4
        )


def is_duplicate(file_hash, file_hashes):
    """
    Check whether hash already exists.
    """

    for value in file_hashes.values():

        if isinstance(value, dict):

            if value["hash"] == file_hash:
                return True

        else:
            if value == file_hash:
                return True

    return False