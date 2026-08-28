import time
import statistics

import pyarrow.compute as pc
import pyarrow.parquet as pq

from index import build_index, find_row_group

PARQUET_PATH = "tracks.parquet"
NUM_TRIALS = 20
TARGET_IDS = [47_318, 1_203_991, 500_000, 1_999_999, 100]


def naive_lookup(path: str, track_id: int):
    table = pq.read_table(path)
    mask = pc.equal(table["track_id"], track_id)
    return table.filter(mask)


def rap_lookup(path: str, index, track_id: int):
    pf = pq.ParquetFile(path)
    rg = find_row_group(index, track_id)
    if rg == -1:
        return None
    row_group_table = pf.read_row_group(rg)
    mask = pc.equal(row_group_table["track_id"], track_id)
    return row_group_table.filter(mask)


def time_it(fn, *args, trials: int = NUM_TRIALS) -> float:
    """Returns the median duration in seconds across `trials` runs."""
    durations = []
    for _ in range(trials):
        start = time.perf_counter()
        fn(*args)
        durations.append(time.perf_counter() - start)
    return statistics.median(durations)


def run_benchmark() -> None:
    print("Building index...")
    index = build_index(PARQUET_PATH)
    print(f"Index built: {len(index)} row groups\n")

    print(f"{'track_id':>10} | {'naive (s)':>10} | {'RAP (s)':>10} | {'speedup':>8}")
    print("-" * 48)

    for track_id in TARGET_IDS:
        naive_time = time_it(naive_lookup, PARQUET_PATH, track_id)
        rap_time = time_it(rap_lookup, PARQUET_PATH, index, track_id)
        speedup = naive_time / rap_time if rap_time > 0 else float("inf")

        print(
            f"{track_id:>10} | {naive_time:>10.5f} | {rap_time:>10.5f} | {speedup:>7.1f}x"
        )


if __name__ == "__main__":
    run_benchmark()
