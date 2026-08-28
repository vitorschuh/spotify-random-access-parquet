from faker import Faker
import random

fake = Faker()
Faker.seed(92)
random.seed(92)


def generate_tracks(n: int) -> list[dict]:
    """Generate n fake track records, sorted by track_id."""
    tracks = []
    for track_id in range(n):
        tracks.append(
            {
                "track_id": track_id,
                "name": fake.sentence(nb_words=3).rstrip("."),
                "artist": fake.name(),
                "album": fake.sentence(nb_words=2).rstrip("."),
                "duration_ms": random.randint(120_000, 300_000),
                "popularity": random.randint(0, 100),
            }
        )

    tracks.sort(key=lambda t: t["track_id"])
    return tracks


if __name__ == "__main__":
    sample = generate_tracks(5)
    for row in sample:
        print(row)
