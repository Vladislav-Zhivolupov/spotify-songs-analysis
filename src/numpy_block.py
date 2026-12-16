import numpy as np

from load_data import load_tracks


def main():
    tracks = load_tracks()

    # популярность треков
    values = np.array([t["track_popularity"] for t in tracks])
    print("Форма массива:", values.shape)
    print("Среднее:", round(values.mean(), 2), "Максимум:", values.max())
    above_average = values[values > values.mean()]
    print("Треков популярнее среднего:", len(above_average))

    # танцевальность и энергичность
    table = np.array([[t["danceability"], t["energy"]] for t in tracks])
    print("Форма таблицы:", table.shape)
    print("Первые 3 строки, 2 столбца:")
    print(table[:3, :2])


if __name__ == "__main__":
    main()