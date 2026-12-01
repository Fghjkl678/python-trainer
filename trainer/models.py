from django.contrib.auth.models import User
from django.db import models


class Topic(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название темы')
    description = models.TextField(verbose_name='Описание')
    icon = models.CharField(max_length=10, default='📘', verbose_name='Иконка (эмодзи)')

    class Meta:
        ordering = ['name']
        verbose_name = 'Тема'
        verbose_name_plural = 'Темы'

    def __str__(self):
        return f"{self.icon} {self.name}"


class Question(models.Model):
    TYPE_MC = 'mc'
    TYPE_ERROR = 'error'
    TYPE_CODE = 'code'

    TYPE_CHOICES = [
        (TYPE_MC, 'С вариантами ответа'),
        (TYPE_ERROR, 'Найди ошибку в коде'),
        (TYPE_CODE, 'Напиши код'),
    ]

    DIFFICULTY_CHOICES = [
        (1, 'Лёгкий'),
        (2, 'Средний'),
        (3, 'Сложный'),
    ]

    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='questions', verbose_name='Тема')
    text = models.TextField(verbose_name='Текст вопроса')
    question_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=TYPE_MC, verbose_name='Тип вопроса')
    code_snippet = models.TextField(blank=True, default='', verbose_name='Фрагмент кода', help_text='Для типов error и code')
    explanation = models.TextField(verbose_name='Пояснение / эталонное решение')
    difficulty = models.IntegerField(choices=DIFFICULTY_CHOICES, default=1, verbose_name='Сложность')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создан')

    class Meta:
        ordering = ['topic', 'difficulty', 'id']
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

    def __str__(self):
        return f"[{self.get_question_type_display()}] {self.text[:60]}"

    @property
    def correct_answers(self):
        """Возвращает список правильных вариантов (для типа mc)."""
        return self.answers.filter(is_correct=True)


class Answer(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='answers',
        verbose_name='Вопрос'
    )
    text = models.TextField(verbose_name='Текст варианта ответа')
    is_correct = models.BooleanField(default=False, verbose_name='Правильный ответ')
    line_number = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='Номер строки с ошибкой',
        help_text='Используется только для типа вопроса "error"'
    )

    class Meta:
        ordering = ['id']
        verbose_name = 'Вариант ответа'
        verbose_name_plural = 'Варианты ответов'

    def __str__(self):
        status = '✓' if self.is_correct else '✗'
        return f"{status} {self.text[:50]}"


class UserProgress(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='progress',
        verbose_name='Пользователь'
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='user_progress',
        verbose_name='Вопрос'
    )
    attempts = models.IntegerField(default=0, verbose_name='Количество попыток')
    correct_attempts = models.IntegerField(default=0, verbose_name='Правильных ответов')
    last_attempt = models.DateTimeField(auto_now=True, verbose_name='Последняя попытка')

    class Meta:
        ordering = ['-last_attempt']
        verbose_name = 'Прогресс пользователя'
        verbose_name_plural = 'Прогресс пользователей'
        unique_together = ['user', 'question']

    def __str__(self):
        return f"{self.user.username} — {self.question} ({self.correct_attempts}/{self.attempts})"

    @property
    def success_rate(self):
        """Процент правильных ответов."""
        if self.attempts == 0:
            return 0
        return round((self.correct_attempts / self.attempts) * 100, 1)

    @property
    def is_mastered(self):
        """Вопрос считается выученным, если 3+ правильных ответа подряд."""
        return self.correct_attempts >= 3 and self.success_rate >= 80
