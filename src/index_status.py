"""Report partial/incomplete indexing instead of silently looking finished (KAN-15)."""
from dataclasses import dataclass, field
from typing import List


@dataclass
class IndexStatus:
    total_files: int
    indexed_files: int
    failed_paths: List[str] = field(default_factory=list)

    @property
    def is_complete(self) -> bool:
        return self.indexed_files == self.total_files and not self.failed_paths

    @property
    def percent(self) -> float:
        if self.total_files == 0:
            return 100.0
        return round(100 * self.indexed_files / self.total_files, 1)

    def summary(self) -> str:
        if self.is_complete:
            return f"Indexing complete ({self.indexed_files} files)."
        return (
            f"Indexing incomplete: {self.indexed_files}/{self.total_files} "
            f"({self.percent}%), {len(self.failed_paths)} failed."
        )
