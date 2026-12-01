# План: Python Trainer

## Архитектура
Браузер → Django → PostgreSQL
              ↓
            Valkey (кеш)

## Структура
python-trainer/
├── spec.md, plan.md, tasks.md, AGENTS.md
├── docker-compose.yml (3 сервиса: web, db, cache)
├── python_trainer/ (настройки Django)
└── trainer/ (приложение: модели, views, шаблоны)

## Модели
- Topic: тема (Циклы, Функции, ООП...)
- Question: вопрос (текст, тип, код, сложность)
- Answer: вариант ответа
- UserProgress: прогресс пользователя

## Кеш Valkey
- topics_list: список тем (TTL 300 сек)
- stats_{user_id}: статистика (TTL 60 сек)