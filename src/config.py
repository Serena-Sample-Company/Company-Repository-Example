"""Load settings from environment variables with defaults (KAN-2)."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    workspace_name: str
    max_index_files: int
    debug: bool


def load_config() -> Config:
    return Config(
        workspace_name=os.environ.get("WORKSPACE_NAME", "default"),
        max_index_files=int(os.environ.get("MAX_INDEX_FILES", "100000")),
        debug=os.environ.get("DEBUG", "false").lower() == "true",
    )
