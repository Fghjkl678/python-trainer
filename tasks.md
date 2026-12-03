# Задачи для агента

## Этап 1: Настройка
- [x] Task 1.1: Создать структуру Django (python_trainer/ + trainer/)
- [x] Task 1.2: Создать Dockerfile
- [x] Task 1.3: Создать docker-compose.yml (web, db, cache)
- [x] Task 1.4: Создать requirements.txt
- [x] Task 1.5: Настроить settings.py (PostgreSQL + Valkey)

## Этап 2: Модели
- [x] Task 2.1: Модель Topic
- [x] Task 2.2: Модель Question
- [x] Task 2.3: Модель Answer
- [x] Task 2.4: Модель UserProgress
- [x] Task 2.5: Зарегистрировать в admin.py
- [x] Task 2.6: Применить миграции

## Этап 3: Данные
- [x] Task 3.0: Зафиксировать Django 5.x и создать суперпользователя
- [x] Task 3.1: Создать load_demo_data
- [x] Task 3.2: Загрузить 5 тем по Python
- [x] Task 3.3: Создать по 3 вопроса на тему

## Этап 4: Views и шаблоны
- [x] Task 4.1: base.html с highlight.js
- [x] Task 4.2: topic_list (с индикатором кеша)
- [x] Task 4.3: quiz (режим экзамена)
- [x] Task 4.3a: Обработка ответов quiz и сохранение прогресса
- [x] Task 4.4: question_detail (тренировка) — заменено Task 4.3/4.3a (quiz + обработка ответов)
- [x] Task 4.5: progress (статистика)
- [x] Task 4.5a: Страница логина через LoginView

## Этап 5: Valkey
- [x] Task 5.1: Создать cache_utils.py
- [x] Task 5.2: Интегрировать кеш в views
- [x] Task 5.3: Добавить индикатор "из Valkey/PostgreSQL"

## Этап 6: Финал
- [x] Task 6.1: Тесты для моделей
- [x] Task 6.2: Тесты для views
- [x] Task 6.3: README.md
- [x] Task 6.4: Проверка docker compose up