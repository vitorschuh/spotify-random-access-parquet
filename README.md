## spotify-random-access-parquet

Spotify was recently created a Random Access Parquet idea to bypass parquets native gap to search (efficiently) specific rows in a big dataset

Quick dev to implement a local bench and see the logic behind tha approach 

Achieved gains of nearly 30x (note: x, no %) in searches across a 2M rows parquet file

If you landed here for nothing: https://engineering.atspotify.com/2026/7/indexing-the-data-lake-for-online-point-queries