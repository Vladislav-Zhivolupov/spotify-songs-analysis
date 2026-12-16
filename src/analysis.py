from pathlib import Path

from load_data import load_tracks

RESULTS_PATH = Path(__file__).resolve().parent.parent / 'results' / 'answers.txt'


def count_rows(tracks):
    return len(tracks)


def mean(values):
    return sum(values) / len(values)


def group_values(tracks, key, value):
#  значения столбца value по категориям столбца key
    groups = {}
    for track in tracks:
        groups.setdefault(track[key], []).append(track[value])
    return groups


def mean_by_group(tracks, key, value):
    return {k: mean(v) for k, v in group_values(tracks, key, value).items()}


def top_category(stats):

    return max(stats, key=stats.get)


def add_duration_minutes(tracks):
# длительность трека в минутах
    for track in tracks:
        track['duration_min'] = track['duration_ms'] / 60000


def main():
    tracks = load_tracks()
    add_duration_minutes(tracks)

    popularity = [t['track_popularity'] for t in tracks]
    by_genre = mean_by_group(tracks, 'playlist_genre', 'track_popularity')
    by_year = mean_by_group(tracks, 'year', 'track_popularity')
    dance = mean_by_group(tracks, 'playlist_genre', 'danceability')
    energy = mean_by_group(tracks, 'playlist_genre', 'energy')
    duration = mean([t['duration_min'] for t in tracks])
    best_genre = top_category(by_genre)

    lines = [
        f'Строк в файле: {count_rows(tracks)}',
        f'Средняя популярность трека: {mean(popularity):.2f}',
        f'Самый популярный жанр: {best_genre} ({by_genre[best_genre]:.2f})',
    ]
    for year in range(2015, 2021):
        lines.append(f'Средняя популярность в {year} году: {by_year[year]:.2f}')
    lines += [
        f'pop: танцевальность {dance['pop']:.3f}, энергичность {energy['pop']:.3f}',
        f'rock: танцевальность {dance['rock']:.3f}, энергичность {energy['rock']:.3f}',
        f'Средняя длительность трека: {duration:.2f} мин.',
    ]

    text = '\n'.join(lines)
    print(text)
    RESULTS_PATH.write_text(text + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()