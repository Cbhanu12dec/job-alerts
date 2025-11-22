import os
from typing import Set

def load_seen_ids(file_path: str) -> Set[str]:
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return set(f.read().splitlines())
    return set()

def save_seen_ids(file_path: str, seen_ids: Set[str]) -> None:
    with open(file_path, "w") as f:
        for job_id in sorted(seen_ids):
            f.write(f"{job_id}\n")
