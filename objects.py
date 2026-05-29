from pathlib import Path
import hashlib

from constants import (
    MINIGIT_DIR,
    OBJECTS_DIR,
    INDEX_FILE,
)

def hash_content(content):
    return hashlib.sha1(content).hexdigest()


def store_object(content):
    object_hash = hash_content(content)

    object_path = (
        Path(MINIGIT_DIR)
        / OBJECTS_DIR
        / object_hash
    )

    if not object_path.exists():
        object_path.write_bytes(content)

    return object_hash

def add_file(file_path):
    with open(file_path, "rb") as f:
        content = f.read()

    object_hash = store_object(content)

    index_path = (
        Path(MINIGIT_DIR)
        / INDEX_FILE
    )

    with open(index_path, "a") as index:
        index.write(
            f"{file_path}:{object_hash}\n"
        )

    print(f"Added {file_path}")
    print(f"Hash: {object_hash}")