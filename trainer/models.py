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
