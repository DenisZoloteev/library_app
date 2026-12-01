


































# from flask import Flask, render_template
# import models

# app = Flask(__name__)
# app.secret_key = 'super_secret_key'  # Нужно для работы flash-сообщений

# # Временные данные, чтобы проверить, что список выводится
# models.items.append(models.Book(1, "Гарри Поттер", "Роулинг", 500))
# models.items.append(models.Magazine(2, "Мурзилка", 12))

# @app.route('/')
# def index():
#     # Передаем наш список items в HTML-шаблон
#     return render_template('index.html', items=models.items)

# if __name__ == '__main__':
#     app.run(debug=True)
