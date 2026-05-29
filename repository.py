from pathlib import Path
from constants import (
    MINIGIT_DIR,
    OBJECTS_DIR,
    REFS_DIR,
    HEAD_FILE,
)


def init_repo():
    repo_path = Path(MINIGIT_DIR)

    if repo_path.exists():
        print("MiniGit repository already exists.")
        return

    repo_path.mkdir()

    (repo_path / OBJECTS_DIR).mkdir()
    (repo_path / REFS_DIR).mkdir()

    head_path = repo_path / HEAD_FILE
    head_path.write_text("main")
    index_path = repo_path / "index"
    index_path.write_text("")

    print("Initialized empty MiniGit repository.")