from pathlib import Path

import matplotlib.pyplot as plt

from analysis import mean_by_group
from load_data import load_tracks

CHARTS_DIR = Path(__file__).resolve().parent.parent / 'charts'


def save(fig, name):
    CHARTS_DIR.mkdir(exist_ok=True)
    fig.savefig(CHARTS_DIR / name, dpi=160, bbox_inches='tight')
    plt.close(fig)


def chart_by_year(tracks):
    # средняя популярность по годам выпуска (1980-2019)
    by_year = mean_by_group(tracks, 'year', 'track_popularity')
    years = [y for y in sorted(by_year) if 1980 <= y <= 2019]
    values = [by_year[y] for y in years]
    fig, ax = plt.subplots()
    ax.plot(years, values)
    ax.set_title('Средняя популярность треков по годам выпуска')
    ax.set_xlabel('Год выпуска')
    ax.set_ylabel('Средняя популярность (0-100)')
    save(fig, 'popularity_by_year.png')


def chart_by_genre(tracks):
    # средняя популярность по жанрам
    by_genre = mean_by_group(tracks, 'playlist_genre', 'track_popularity')
    genres = sorted(by_genre, key=by_genre.get, reverse=True)
    values = [by_genre[g] for g in genres]
    fig, ax = plt.subplots()
    ax.bar(genres, values)
    ax.set_ylim(bottom=0)
    ax.set_title('Средняя популярность треков по жанрам')
    ax.set_xlabel('Жанр')
    ax.set_ylabel('Средняя популярность (0-100)')
    save(fig, 'popularity_by_genre.png')


def chart_histogram(tracks):
    # распределение популярности гистограмма
    values = [t['track_popularity'] for t in tracks]
    fig, ax = plt.subplots()
    ax.hist(values, bins=20)
    ax.set_title('Распределение популярности треков')
    ax.set_xlabel('Популярность (0-100)')
    ax.set_ylabel('Количество треков')
    save(fig, 'popularity_hist.png')


def chart_scatter(tracks):
    # танцевальность и энергичность
    dance = [t['danceability'] for t in tracks]
    energy = [t['energy'] for t in tracks]
    fig, ax = plt.subplots()
    ax.scatter(dance, energy, s=4, alpha=0.15)
    ax.set_title('Танцевальность и энергичность треков')
    ax.set_xlabel('Танцевальность (0-1)')
    ax.set_ylabel('Энергичность (0-1)')
    save(fig, 'dance_vs_energy.png')


def main():
    tracks = load_tracks()
    chart_by_year(tracks)
    chart_by_genre(tracks)
    chart_histogram(tracks)
    chart_scatter(tracks)
    print('Графики сохранены в', CHARTS_DIR)


if __name__ == '__main__':
    main()