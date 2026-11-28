"""Benchmark indexing time across synthetic repository sizes (KAN-5)."""
import os
import tempfile
import time

from src.indexer import index_repository

SIZES = [100, 1_000, 10_000]  # number of files


def build_repo(root: str, n_files: int) -> None:
    for i in range(n_files):
        sub = os.path.join(root, f"dir_{i % 50}")
        os.makedirs(sub, exist_ok=True)
        with open(os.path.join(sub, f"file_{i}.txt"), "w") as f:
            f.write("x" * 256)


def main() -> None:
    print(f"{'files':>10} {'seconds':>10} {'files/sec':>12}")
    for n in SIZES:
        with tempfile.TemporaryDirectory() as tmp:
            build_repo(tmp, n)
            start = time.perf_counter()
            index_repository(tmp)
            elapsed = time.perf_counter() - start
            print(f"{n:>10} {elapsed:>10.3f} {n / elapsed:>12.0f}")


if __name__ == "__main__":
    main()
