from django.shortcuts import render, get_object_or_404
from .models import Topic, Question, Answer
from .cache_utils import get_cached_topics

def topic_list(request):
    topics, from_cache = get_cached_topics()
    return render(request, 'trainer/topic_list.html', {
        'topics': topics,
        'from_cache': from_cache,
    })

def quiz(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    questions = Question.objects.filter(topic=topic).prefetch_related('answers')
    return render(request, 'trainer/quiz.html', {
        'topic': topic,
        'questions': questions,
    })
