from django.shortcuts import render

from trainer.cache_utils import get_cached_topics


def topic_list(request):
    topics, from_cache = get_cached_topics()
    return render(request, 'trainer/topic_list.html', {
        'topics': topics,
        'from_cache': from_cache,
    })
