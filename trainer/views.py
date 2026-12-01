from django.shortcuts import render
from django.http import HttpResponse


def topic_list(request):
    return HttpResponse('Python Trainer')
