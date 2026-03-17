# Coffee Analyzer 

Анализ потребления кофе студентами во время подготовки к экзаменам.

## Установка
    1. Клонируйте репозиторий:
    ```bash
    git clone https://github.com/MaximJuvaga/coffee_analyzer.git
    cd coffee_analyzer

    2. Установите зависимости:
    pip install -r requirements.txt.

## Использование
1. Базовый запуск:
python main.py --files data/math.csv data/physics.csv data/programming.csv --report median_coffee

2. Запуск с сохранением в файл:
python main.py -f data/math.csv data/physics.csv data/programming.csv -r median_coffee --output report.txt

3. Помощь:
python main.py --help

### Скриншоты:
![Запуск программы и сохранение данных в файл](images/run_console.png)
![Запуск тестов](images/tests.png)

## Запуск тестов:
    python -m pytest tests/ -v

## Требования:
    1.Python 3.8+
    pytest>=7.0.0

