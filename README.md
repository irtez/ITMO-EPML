# Car Price Prediction ML Project

> Демонстрационный ML проект с фокусом на инженерных практиках

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📋 Описание

Этот репозиторий демонстрирует лучшие практики разработки ML проектов, включая:

- 🏗️ Структурированная организация кода
- 🔧 Настроенные инструменты качества кода (Black, Ruff, MyPy)
- 🪝 Pre-commit hooks для автоматической проверки
- 📦 Управление зависимостями через Poetry
- 🐳 Docker контейнеризация
- 🧪 Тестирование с pytest

**Задача ML**: Предсказание цены автомобиля на основе его характеристик (регрессия).

## 🚀 Быстрый старт

### Предварительные требования

- Python 3.10+
- Poetry
- Docker (опционально)

### Установка

```bash
# Клонирование репозитория
git clone <repository-url>
cd ITMO-EPML

# Установка зависимостей через Poetry
poetry install

# Активация виртуального окружения
poetry shell

# Установка pre-commit hooks
pre-commit install
```

### Альтернативный запуск через Docker

```bash
# Сборка и запуск
docker-compose up ml-train

# Или просто сборка образа
docker build -t car-price-prediction .
```

## 📁 Структура проекта

```
ITMO-EPML/
├── config/                 # Конфигурационные файлы Hydra
│   ├── config.yaml
│   ├── data/
│   │   └── default.yaml
│   └── model/
│       ├── linear_regression.yaml
│       └── random_forest.yaml
├── data/                   # Данные (не версионируются)
│   └── CarPrice_Assignment.csv
├── logs/                   # Логи приложения
├── models/                 # Сохраненные модели
├── notebooks/              # Jupyter notebooks для исследований
├── outputs/                # Результаты экспериментов
├── src/                    # Исходный код
│   ├── config/             # Настройки приложения
│   │   └── settings.py
│   ├── data/               # Загрузка и обработка данных
│   │   ├── load_data.py
│   │   └── preprocessing.py
│   ├── features/           # Создание признаков
│   │   └── build_features.py
│   ├── models/             # Обучение и оценка моделей
│   │   ├── train_model.py
│   │   └── evaluate.py
│   ├── utils/              # Вспомогательные функции
│   │   └── logging.py
│   ├── train.py            # CLI для обучения
│   └── predict.py          # CLI для предсказаний
├── tests/                  # Тесты
│   ├── conftest.py
│   ├── test_data.py
│   └── test_models.py
├── .env.example            # Пример переменных окружения
├── .gitignore              # Игнорируемые файлы Git
├── .pre-commit-config.yaml # Настройки pre-commit
├── docker-compose.yml      # Docker Compose конфигурация
├── Dockerfile              # Dockerfile для сборки образа
├── pyproject.toml          # Конфигурация проекта и зависимости
└── README.md               # Этот файл
```

## 🔧 Использование

### Обучение модели

```bash
# Базовое обучение (Random Forest)
python -m src.train

# Обучение с указанием модели
python -m src.train --model linear_regression

# Обучение с кастомными данными
python -m src.train --data path/to/data.csv --output models/
```

### Предсказания

```bash
# Предсказание на новых данных
python -m src.predict models/random_forest.joblib --input new_data.csv
```

### Запуск тестов

```bash
# Запуск всех тестов
pytest

# Запуск с покрытием
pytest --cov=src --cov-report=html

# Запуск только unit тестов
pytest -m unit
```

## 🛠️ Инструменты качества кода

### Форматирование

```bash
# Black - форматирование кода
black src tests

# isort - сортировка импортов
isort src tests
```

### Линтинг

```bash
# Ruff - быстрый линтер
ruff check src tests

# MyPy - проверка типов
mypy src

# Bandit - проверка безопасности
bandit -r src
```

### Pre-commit

```bash
# Установка hooks
pre-commit install

# Запуск вручную на всех файлах
pre-commit run --all-files

# Обновление hooks
pre-commit autoupdate
```

## 📊 Датасет

Используется датасет [Car Price Prediction](https://www.kaggle.com/datasets/hellbuoy/car-price-prediction) с характеристиками автомобилей:

- **Целевая переменная**: `price` (цена автомобиля)
- **Признаки**: марка, тип кузова, тип двигателя, мощность, расход топлива и др.
- **Размер**: ~200 записей

## 🐳 Docker

### Сборка образа

```bash
docker build -t car-price-prediction .
```

### Запуск контейнера

```bash
# Обучение модели
docker run -v $(pwd)/models:/app/models car-price-prediction

# MLflow сервер
docker-compose up mlflow

# Jupyter для разработки
docker-compose up jupyter
```

## 📝 Конфигурация

Проект использует несколько уровней конфигурации:

1. **pyproject.toml** - зависимости и настройки инструментов
2. **Hydra configs** - параметры экспериментов
3. **.env** - переменные окружения
4. **Pydantic Settings** - типизированная конфигурация в коде

## 🤝 Разработка

### Git Workflow

```bash
# Создание feature ветки
git checkout -b feature/new-feature

# После разработки
git add .
git commit -m "feat: добавлена новая функция"

# Push и создание PR
git push origin feature/new-feature
```

### Соглашения о коммитах

Используется [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - новая функциональность
- `fix:` - исправление бага
- `docs:` - документация
- `refactor:` - рефакторинг кода
- `test:` - добавление тестов
- `chore:` - обслуживание проекта

## 📄 Лицензия

MIT License - см. файл [LICENSE](LICENSE)

## 👤 Автор

Your Name - your.email@example.com
