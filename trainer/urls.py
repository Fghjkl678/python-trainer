from django.urls import path
from . import views

urlpatterns = [
    path('', views.topic_list, name='topic_list'),
    path('quiz/<int:topic_id>/', views.quiz, name='quiz'),
    path('progress/', views.progress, name='progress'),
]
