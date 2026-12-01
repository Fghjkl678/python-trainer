from django.contrib import admin
from .models import Topic, Question, Answer, UserProgress


class AnswerInline(admin.TabularInline):
    """Варианты ответов отображаются прямо на странице вопроса."""
    model = Answer
    extra = 3  # показывать 3 пустых поля для новых вариантов
    fields = ['text', 'is_correct', 'line_number']


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'description']
    search_fields = ['name']
    ordering = ['name']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text_short', 'topic', 'question_type', 'difficulty', 'created_at']
    list_filter = ['topic', 'question_type', 'difficulty']
    search_fields = ['text', 'code_snippet']
    inlines = [AnswerInline]
    ordering = ['topic', 'difficulty']

    def text_short(self, obj):
        return obj.text[:60]
    text_short.short_description = 'Вопрос'


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'question', 'attempts', 'correct_attempts', 'last_attempt', 'success_rate']
    list_filter = ['user']
    readonly_fields = ['last_attempt']
