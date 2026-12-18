# Анализ треков Spotify

Автор : Живолупов Владислав Игоревич мм-4

## Данные

Файл 'data/source.csv': 'spotify\_songs.csv' из проекта TidyTuesday
(выпуск 2020-01-21). 32 833 трека, 23 столбца: жанр плейлиста,
популярность, танцевальность, энергичность, длительность, дата выпуска альбома и др.

## Bonpoc

Какие жанры Spotify популярнее всего, чем они отличаются по
танцевальности и энергичности и как менялась популярность треков
по годам выпуска?

## Как запустить

Нужен Python 3 и пакеты 'numpy' и 'matplotlib':

pip install numpy matplotlib

Все команды для работы с проектом запускаются из корня:

python src/load\_data.py
python src/analysis.py
python src/numpy\_block.py
python src/charts.py

## Структура

* *data/* - исходный CSV
* *src/* - код: чтение данных, расчёты, NumPy, графики
* *results/answers.txt* - ответы на вопросы по данным
* *charts/* - графики Matplotlib
* *dashboard/* - ссылка на дашборд DataLens и скриншот
* *report.md* - выводы и ограничение данных

## Дашборд

DataLens: https://datalens.yandex/7pnko045lx0ep?\_share\_link=public
Скриншот: 'dashboard/dashboard.png'
По умолчанию на дашборде выбраны годы 1980-2019



проверка чтения CSV

расчёты, создаёт results/answers.txt

задания на NumPy

4 графика, сохраняет их в charts/

