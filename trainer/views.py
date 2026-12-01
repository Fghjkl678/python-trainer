from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Topic, Question, Answer, UserProgress
from .cache_utils import get_cached_topics, get_cached_stats, invalidate_user_stats


def _normalize_code(text):
    """Приводим код к единому виду: CRLF -> LF и убираем крайние пробелы."""
    return text.replace('\r\n', '\n').replace('\r', '\n').strip()


def topic_list(request):
    topics, from_cache = get_cached_topics()
    return render(request, 'trainer/topic_list.html', {
        'topics': topics,
        'from_cache': from_cache,
    })

def quiz(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    questions = Question.objects.filter(topic=topic).prefetch_related('answers')
    
    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        question = get_object_or_404(Question, id=question_id, topic=topic)
        
        # Создаём или получаем прогресс пользователя (для анонимных — используем request.session)
        # Для простоты пока работаем без авторизации
        user = request.user if request.user.is_authenticated else None
        
        if question.question_type in ['mc', 'error']:
            answer_id = request.POST.get('answer_id')
            if answer_id:
                answer = get_object_or_404(Answer, id=answer_id, question=question)
                is_correct = answer.is_correct
                
                # Обновляем прогресс
                if user:
                    progress, created = UserProgress.objects.get_or_create(user=user, question=question)
                    progress.attempts += 1
                    if is_correct:
                        progress.correct_attempts += 1
                    progress.save()
                    invalidate_user_stats(user)
                
                if is_correct:
                    messages.success(request, f'✓ Правильно! {question.explanation}')
                else:
                    messages.error(request, f'✗ Неправильно. {question.explanation}')
        
        elif question.question_type == 'code':
            code_answer = request.POST.get('code_answer', '').strip()
            if code_answer:
                # Сравниваем с эталоном: нормализуем переводы строк и пробелы.
                # В объяснении могут быть несколько решений, разделённых строками-комментариями.
                actual = _normalize_code(code_answer)
                expected_raw = _normalize_code(question.explanation)

                blocks = []
                current = []
                for line in expected_raw.split('\n'):
                    if line.strip().startswith('#'):
                        if current:
                            blocks.append('\n'.join(current))
                            current = []
                    else:
                        current.append(line)
                if current:
                    blocks.append('\n'.join(current))

                candidates = [expected_raw] + blocks
                is_correct = any(
                    actual == candidate or actual.replace(' ', '') == candidate.replace(' ', '')
                    for candidate in candidates
                    if candidate.strip()
                )
                
                if user:
                    progress, created = UserProgress.objects.get_or_create(user=user, question=question)
                    progress.attempts += 1
                    if is_correct:
                        progress.correct_attempts += 1
                    progress.save()
                    invalidate_user_stats(user)
                
                if is_correct:
                    messages.success(request, '✓ Правильно! Отличная работа!')
                else:
                    messages.error(request, f'✗ Не совсем. Эталонное решение:\n{question.explanation}')
        
        return redirect('quiz', topic_id=topic.id)
    
    return render(request, 'trainer/quiz.html', {
        'topic': topic,
        'questions': questions,
    })

@login_required
def progress(request):
    stats, from_cache = get_cached_stats(request.user)
    return render(request, 'trainer/progress.html', {
        'stats': stats,
        'from_cache': from_cache,
    })
