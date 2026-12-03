# Python Trainer 🐍

Тренажёр для подготовки к экзамену по Python.

## Функционал

- **5 тем для изучения**, по 3 вопроса в каждой — всего **15 вопросов**:
  - **Циклы** — `for`, `while`, `range`
  - **Функции** — `def`, `return`, параметры и аргументы
  - **ООП** — классы, объекты, наследование, инкапсуляция
  - **Исключения** — `try`, `except`, `raise`
  - **Списки** — `list`, `append`, срезы, методы списков
- **3 типа вопросов** (по 5 каждого):
  - С вариантами ответа (multiple choice)
  - Найди ошибку в коде
  - Напиши код
- **Режимы**: тренировка и экзамен
- **Статистика прогресса** по каждой теме
- **Кеш Valkey** для списка тем и статистики (TTL 5 минут)

## Технологии

- **Backend**: Django 5.x
- **База данных**: PostgreSQL 15
- **Кеш**: Valkey (совместим с Redis)
- **Контейнеризация**: Docker + docker-compose
- **Подсветка синтаксиса**: highlight.js

## Быстрый старт

### 1. Установи Docker Desktop

Скачай с [docker.com](https://www.docker.com/products/docker-desktop/)

### 2. Клонируй репозиторий

```bash
git clone https://github.com/Fghjkl678/python-trainer.git
cd python-trainer
```

### 3. Запусти проект

```bash
docker compose up --build
```
