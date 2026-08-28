import bisect

import pyarrow.parquet as pq

PARQUET_PATH = "tracks.parquet"


def build_index(path: str = PARQUET_PATH) -> list[tuple[int, int]]:
    """
    Returns a list of (min_track_id, max_track_id) tuples, one per
    row group, in row-group order. Row group i's range is entry i.
    """
    pf = pq.ParquetFile(path)
    index = []

    for i in range(pf.num_row_groups):
        rg_meta = pf.metadata.row_group(i)
        # column(0) == track_id
        col_stats = rg_meta.column(0).statistics
        index.append((col_stats.min, col_stats.max))

    return index


def find_row_group(index: list[tuple[int, int]], track_id: int) -> int:
    """
    Binary search the index for the row group whose range contains
    track_id. Returns the row group index, or -1 if not found.
    """
    mins = [r[0] for r in index]
    pos = bisect.bisect_right(mins, track_id) - 1

    if pos < 0:
        return -1

    min_id, max_id = index[pos]
    if min_id <= track_id <= max_id:
        return pos
    return -1


if __name__ == "__main__":
    index = build_index()
    print(f"Index built: {len(index)} row groups")
    print(f"First 3 entries (min_id, max_id): {index[:3]}")

    target = 47_318
    rg = find_row_group(index, target)
    print(f"track_id {target} -> row group {rg} (range {index[rg]})")
