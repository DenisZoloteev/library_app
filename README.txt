# Моя библиотека (Flask)

## Как запустить
1. Установи Flask, если ещё не установлен:
   pip install flask
2. Запусти приложение:
   python app.py
3. Открой в браузере: http://127.0.0.1:5000/

## Структура проекта
library_app/
├── app.py               # Flask-приложение (маршруты)
├── models.py            # Модели: LibraryItem, Book, Magazine
└── templates/
    ├── base.html        # Общий каркас страницы
    └── index.html       # Список изданий
