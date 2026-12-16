import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / 'data' / 'source.csv'

NUMERIC_COLUMNS = [
    'track_popularity', 'danceability', 'energy', 'loudness',
    'speechiness', 'acousticness', 'valence', 'tempo', 'duration_ms',
]


def load_tracks(path=DATA_PATH):

    tracks = []
    with open(path, encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            for col in NUMERIC_COLUMNS:
                row[col] = float(row[col])
            row['year'] = int(row['track_album_release_date'][:4])
            tracks.append(row)
    return tracks


if __name__ == '__main__':
    tracks = load_tracks()
    print('Строк прочитано:', len(tracks))
    print('Первая строка:', tracks[0]['track_name'], tracks[0]['year'])