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
