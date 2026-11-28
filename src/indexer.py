"""Minimal file indexer used as the benchmark target."""
import os
from typing import Dict, List


def index_repository(root: str) -> Dict[str, int]:
    """Walk `root` and return {relative_path: size_in_bytes} for every file."""
    index: Dict[str, int] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            full = os.path.join(dirpath, name)
            index[os.path.relpath(full, root)] = os.path.getsize(full)
    return index


def list_indexed_files(index: Dict[str, int]) -> List[str]:
    return sorted(index)
