import pyarrow as pa
import pyarrow.parquet as pq

from seed import generate_tracks

NUM_ROWS = 2_000_000
ROW_GROUP_SIZE = 2_000
OUTPUT_PATH = "tracks.parquet"


def write_dataset() -> None:
    tracks = generate_tracks(NUM_ROWS)

    table = pa.Table.from_pylist(tracks)

    pq.write_table(
        table,
        OUTPUT_PATH,
        row_group_size=ROW_GROUP_SIZE,
    )

    pf = pq.ParquetFile(OUTPUT_PATH)
    print(f"Wrote {NUM_ROWS} rows to {OUTPUT_PATH}")
    print(f"Row groups: {pf.num_row_groups}")
    print(f"Rows in row group 0: {pf.metadata.row_group(0).num_rows}")


if __name__ == "__main__":
    write_dataset()
