# AGENTS.md

## О проекте
Python Trainer — тренажёр для подготовки к экзамену по Python.
Стек: Django 5, PostgreSQL 15, Valkey, Docker.

## Процесс (SDD)
1. Агент читает tasks.md
2. Выполняет задачи по порядку
3. Ждёт ревью студента после каждой задачи
4. Студент делает коммит

## Правила кода
- Function-based views
- Модели имеют __str__ и Meta.ordering
- Подсветка кода через highlight.js
- Кеш через django.core.cache

## Коммиты
Формат: `feat: Task X.Y — описание`