from django.core.cache import cache

def get_cached_topics():
    """Получить список тем из кеша Valkey или из PostgreSQL"""
    topics = cache.get('topics_list')
    if topics is None:
        from trainer.models import Topic
        topics = list(Topic.objects.all().values('id', 'name', 'description', 'icon'))
        cache.set('topics_list', topics, timeout=300)  # 5 минут
        return topics, False  # из PostgreSQL
    return topics, True  # из Valkey (кеш)

def invalidate_topics_cache():
    """Очистить кеш при изменении тем"""
    cache.delete('topics_list')

def get_cached_stats(user):
    """Получить статистику пользователя из кеша Valkey или из PostgreSQL"""
    if not user or not user.is_authenticated:
        return {}, False
    
    cache_key = f'stats_{user.id}'
    stats = cache.get(cache_key)
    if stats is None:
        from trainer.models import UserProgress
        progress_list = UserProgress.objects.filter(user=user).select_related('question__topic')
        stats = {}
        for p in progress_list:
            topic_name = p.question.topic.name
            if topic_name not in stats:
                stats[topic_name] = {'total': 0, 'correct': 0, 'mastered': 0}
            stats[topic_name]['total'] += p.attempts
            stats[topic_name]['correct'] += p.correct_attempts
            if p.is_mastered:
                stats[topic_name]['mastered'] += 1
        cache.set(cache_key, stats, timeout=60)  # 1 минута
        return stats, False  # из PostgreSQL
    return stats, True  # из Valkey

def invalidate_user_stats(user):
    """Очистить кеш статистики пользователя"""
    if user and user.is_authenticated:
        cache.delete(f'stats_{user.id}')
