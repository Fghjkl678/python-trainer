from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import TestCase

from .models import Answer, Question, Topic, UserProgress


class TopicListViewTest(TestCase):
    def setUp(self):
        cache.clear()
        self.topic = Topic.objects.create(
            name='Циклы',
            description='Описание темы',
            icon='🔄'
        )

    def test_topic_list_from_database_then_cache(self):
        first = self.client.get('/')
        self.assertEqual(first.status_code, 200)
        self.assertContains(first, 'Циклы')
        self.assertContains(first, 'PostgreSQL')

        second = self.client.get('/')
        self.assertEqual(second.status_code, 200)
        self.assertContains(second, 'Valkey')


class QuizViewTest(TestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user(username='testuser', password='test123')
        self.topic = Topic.objects.create(name='Циклы', description='desc', icon='🔄')
        self.question = Question.objects.create(
            topic=self.topic,
            text='Вопрос про цикл?',
            question_type='mc',
            difficulty=1,
            explanation='Потому что range(3) даёт три значения'
        )
        self.correct = Answer.objects.create(
            question=self.question, text='3 раза', is_correct=True
        )
        self.wrong = Answer.objects.create(
            question=self.question, text='2 раза', is_correct=False
        )
        self.url = '/quiz/{}/'.format(self.topic.id)
        self.client.force_login(self.user)

    def test_quiz_page_shows_questions(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Вопрос про цикл?')
        self.assertContains(response, '3 раза')

    def test_correct_answer_saves_progress(self):
        response = self.client.post(self.url, {
            'question_id': self.question.id,
            'answer_id': self.correct.id,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, self.url)

        progress = UserProgress.objects.get(user=self.user, question=self.question)
        self.assertEqual(progress.attempts, 1)
        self.assertEqual(progress.correct_attempts, 1)

    def test_wrong_answer_does_not_increase_correct(self):
        self.client.post(self.url, {
            'question_id': self.question.id,
            'answer_id': self.wrong.id,
        })
        progress = UserProgress.objects.get(user=self.user, question=self.question)
        self.assertEqual(progress.attempts, 1)
        self.assertEqual(progress.correct_attempts, 0)

    def test_code_answer_with_etalon_is_correct(self):
        code_question = Question.objects.create(
            topic=self.topic,
            text='Напиши код',
            question_type='code',
            difficulty=1,
            explanation='print(1)'
        )
        response = self.client.post(self.url, {
            'question_id': code_question.id,
            'code_answer': 'print(1)',
        })
        self.assertEqual(response.status_code, 302)
        progress = UserProgress.objects.get(user=self.user, question=code_question)
        self.assertEqual(progress.correct_attempts, 1)

    def test_missing_topic_returns_404(self):
        self.assertEqual(self.client.get('/quiz/9999/').status_code, 404)


class ProgressViewTest(TestCase):
    def setUp(self):
        cache.clear()
        self.user = User.objects.create_user(username='testuser', password='test123')

    def test_anonymous_is_redirected_to_login(self):
        response = self.client.get('/progress/')
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith('/accounts/login/'))
        self.assertIn('next=/progress/', response.url)

    def test_progress_page_for_user(self):
        self.client.force_login(self.user)
        response = self.client.get('/progress/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Мой прогресс')
        self.assertContains(response, 'PostgreSQL')


class LoginViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='test123')

    def test_login_page_opens(self):
        response = self.client.get('/accounts/login/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Вход в систему')

    def test_login_redirects_to_progress(self):
        response = self.client.post('/accounts/login/', {
            'username': 'testuser',
            'password': 'test123',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/progress/')

    def test_logout_redirects_to_home(self):
        self.client.force_login(self.user)
        response = self.client.post('/accounts/logout/')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/')
