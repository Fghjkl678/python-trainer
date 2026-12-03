from django.test import TestCase
from django.contrib.auth.models import User
from .models import Topic, Question, Answer, UserProgress

class TopicModelTest(TestCase):
    def setUp(self):
        self.topic = Topic.objects.create(
            name='Тестовая тема',
            description='Описание',
            icon='🧪'
        )
    
    def test_topic_creation(self):
        self.assertEqual(self.topic.name, 'Тестовая тема')
        self.assertEqual(str(self.topic), '🧪 Тестовая тема')
    
    def test_topic_ordering(self):
        topic2 = Topic.objects.create(name='А тема', description='test', icon='📘')
        topics = list(Topic.objects.all())
        self.assertEqual(topics[0].name, 'А тема')

class QuestionModelTest(TestCase):
    def setUp(self):
        self.topic = Topic.objects.create(name='Тема', description='desc', icon='📘')
        self.question = Question.objects.create(
            topic=self.topic,
            text='Тестовый вопрос',
            question_type='mc',
            difficulty=1,
            explanation='Пояснение'
        )
    
    def test_question_creation(self):
        self.assertEqual(self.question.text, 'Тестовый вопрос')
        self.assertIn('[С вариантами ответа]', str(self.question))

class AnswerModelTest(TestCase):
    def setUp(self):
        self.topic = Topic.objects.create(name='Тема', description='desc', icon='📘')
        self.question = Question.objects.create(
            topic=self.topic,
            text='Вопрос',
            question_type='mc',
            explanation='Пояснение'
        )
        self.answer = Answer.objects.create(
            question=self.question,
            text='Правильный ответ',
            is_correct=True
        )
    
    def test_answer_creation(self):
        self.assertTrue(self.answer.is_correct)
        self.assertIn('✓', str(self.answer))

class UserProgressModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='test123')
        self.topic = Topic.objects.create(name='Тема', description='desc', icon='📘')
        self.question = Question.objects.create(
            topic=self.topic,
            text='Вопрос',
            question_type='mc',
            explanation='Пояснение'
        )
        self.progress = UserProgress.objects.create(
            user=self.user,
            question=self.question,
            attempts=5,
            correct_attempts=4
        )
    
    def test_progress_creation(self):
        self.assertEqual(self.progress.attempts, 5)
        self.assertEqual(self.progress.correct_attempts, 4)
    
    def test_success_rate(self):
        self.assertEqual(self.progress.success_rate, 80.0)
    
    def test_is_mastered(self):
        self.assertTrue(self.progress.is_mastered)

from django.test import Client
from django.core.cache import cache

class TopicListViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        cache.clear()
        Topic.objects.create(name='Тема 1', description='desc', icon='📘')
    
    def test_topic_list_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_topic_list_contains_topics(self):
        response = self.client.get('/')
        self.assertContains(response, 'Тема 1')

class QuizViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.topic = Topic.objects.create(name='Тема', description='desc', icon='📘')
        self.question = Question.objects.create(
            topic=self.topic,
            text='Вопрос',
            question_type='mc',
            explanation='Пояснение'
        )
    
    def test_quiz_status_code(self):
        response = self.client.get(f'/quiz/{self.topic.id}/')
        self.assertEqual(response.status_code, 200)
    
    def test_quiz_contains_question(self):
        response = self.client.get(f'/quiz/{self.topic.id}/')
        self.assertContains(response, 'Вопрос')

class ProgressViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='test123')
    
    def test_progress_requires_login(self):
        response = self.client.get('/progress/')
        self.assertEqual(response.status_code, 302)
    
    def test_progress_for_authenticated_user(self):
        self.client.login(username='testuser', password='test123')
        response = self.client.get('/progress/')
        self.assertEqual(response.status_code, 200)
