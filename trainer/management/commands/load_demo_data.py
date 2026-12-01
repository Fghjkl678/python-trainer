from django.core.management.base import BaseCommand
from trainer.models import Topic, Question, Answer

class Command(BaseCommand):
    help = 'Загружает демо-данные: 5 тем по Python и по 3 вопроса на каждую'

    def handle(self, *args, **kwargs):
        # Очищаем старые данные
        Answer.objects.all().delete()
        Question.objects.all().delete()
        Topic.objects.all().delete()

        # Тема 1: Циклы
        topic1 = Topic.objects.create(
            name='Циклы',
            description='for, while, range и другие циклы в Python',
            icon='🔄'
        )
        
        # Вопрос 1.1 (mc - с вариантами)
        q1 = Question.objects.create(
            topic=topic1,
            text='Сколько раз выполнится цикл: for i in range(3): print(i)?',
            question_type='mc',
            difficulty=1,
            explanation='range(3) генерирует числа 0, 1, 2 — всего 3 значения, поэтому цикл выполнится 3 раза.'
        )
        Answer.objects.create(question=q1, text='2 раза', is_correct=False)
        Answer.objects.create(question=q1, text='3 раза', is_correct=True)
        Answer.objects.create(question=q1, text='4 раза', is_correct=False)

        # Вопрос 1.2 (error - найти ошибку)
        q2 = Question.objects.create(
            topic=topic1,
            text='Найди ошибку в коде:\nfor i in range(5)\n    print(i)',
            question_type='error',
            code_snippet='for i in range(5)\n    print(i)',
            difficulty=2,
            explanation='После range(5) отсутствует двоеточие. Правильно: for i in range(5):'
        )
        Answer.objects.create(question=q2, text='Строка 1: отсутствует двоеточие после range(5)', is_correct=True)
        Answer.objects.create(question=q2, text='Строка 2: неправильная функция print', is_correct=False)

        # Вопрос 1.3 (code - написать код)
        q3 = Question.objects.create(
            topic=topic1,
            text='Напиши цикл, который выводит числа от 1 до 5',
            question_type='code',
            difficulty=2,
            explanation='for i in range(1, 6):\n    print(i)'
        )

        # Тема 2: Функции
        topic2 = Topic.objects.create(
            name='Функции',
            description='def, return, параметры и аргументы функций',
            icon='⚙️'
        )
        
        q4 = Question.objects.create(
            topic=topic2,
            text='Что вернёт функция: def add(a, b): return a + b; result = add(2, 3)?',
            question_type='mc',
            difficulty=1,
            explanation='Функция складывает 2 и 3, возвращает 5.'
        )
        Answer.objects.create(question=q4, text='23', is_correct=False)
        Answer.objects.create(question=q4, text='5', is_correct=True)
        Answer.objects.create(question=q4, text='None', is_correct=False)

        q5 = Question.objects.create(
            topic=topic2,
            text='Найди ошибку:\ndef hello()\nprint("Hi")',
            question_type='error',
            code_snippet='def hello()\nprint("Hi")',
            difficulty=2,
            explanation='После def hello() отсутствует двоеточие, и print должен быть с отступом.'
        )
        Answer.objects.create(question=q5, text='Строка 1: нет двоеточия после hello()', is_correct=True)
        Answer.objects.create(question=q5, text='Строка 2: нет отступа у print', is_correct=False)

        q6 = Question.objects.create(
            topic=topic2,
            text='Напиши функцию square(x), которая возвращает x в квадрате',
            question_type='code',
            difficulty=2,
            explanation='def square(x):\n    return x * x'
        )

        # Тема 3: ООП
        topic3 = Topic.objects.create(
            name='ООП',
            description='Классы, объекты, наследование, инкапсуляция',
            icon='🏗️'
        )
        
        q7 = Question.objects.create(
            topic=topic3,
            text='Какое ключевое слово используется для создания класса в Python?',
            question_type='mc',
            difficulty=1,
            explanation='Для создания класса используется ключевое слово class.'
        )
        Answer.objects.create(question=q7, text='def', is_correct=False)
        Answer.objects.create(question=q7, text='class', is_correct=True)
        Answer.objects.create(question=q7, text='object', is_correct=False)

        q8 = Question.objects.create(
            topic=topic3,
            text='Найди ошибку:\nclass Dog:\n    def __init__(self, name)\n        self.name = name',
            question_type='error',
            code_snippet='class Dog:\n    def __init__(self, name)\n        self.name = name',
            difficulty=2,
            explanation='После def __init__(self, name) отсутствует двоеточие.'
        )
        Answer.objects.create(question=q8, text='Строка 2: нет двоеточия после __init__', is_correct=True)
        Answer.objects.create(question=q8, text='Строка 3: неправильное присваивание', is_correct=False)

        q9 = Question.objects.create(
            topic=topic3,
            text='Напиши класс Person с методом __init__, принимающим name',
            question_type='code',
            difficulty=2,
            explanation='class Person:\n    def __init__(self, name):\n        self.name = name'
        )

        # Тема 4: Исключения
        topic4 = Topic.objects.create(
            name='Исключения',
            description='try, except, raise, обработка ошибок',
            icon='⚠️'
        )
        
        q10 = Question.objects.create(
            topic=topic4,
            text='Какой блок используется для обработки исключений?',
            question_type='mc',
            difficulty=1,
            explanation='Для обработки исключений используется блок try-except.'
        )
        Answer.objects.create(question=q10, text='if-else', is_correct=False)
        Answer.objects.create(question=q10, text='try-except', is_correct=True)
        Answer.objects.create(question=q10, text='for-in', is_correct=False)

        q11 = Question.objects.create(
            topic=topic4,
            text='Найди ошибку:\ntry:\n    x = 1 / 0\nexcept:\nprint("Error")',
            question_type='error',
            code_snippet='try:\n    x = 1 / 0\nexcept:\nprint("Error")',
            difficulty=2,
            explanation='print("Error") должен быть с отступом внутри блока except.'
        )
        Answer.objects.create(question=q11, text='Строка 4: print без отступа', is_correct=True)
        Answer.objects.create(question=q11, text='Строка 2: деление на ноль', is_correct=False)

        q12 = Question.objects.create(
            topic=topic4,
            text='Напиши код, который обрабатывает ZeroDivisionError',
            question_type='code',
            difficulty=2,
            explanation='try:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print("Деление на ноль!")'
        )

        # Тема 5: Списки
        topic5 = Topic.objects.create(
            name='Списки',
            description='list, append, slice, методы списков',
            icon='📋'
        )
        
        q13 = Question.objects.create(
            topic=topic5,
            text='Какой метод добавляет элемент в конец списка?',
            question_type='mc',
            difficulty=1,
            explanation='Метод append() добавляет элемент в конец списка.'
        )
        Answer.objects.create(question=q13, text='add()', is_correct=False)
        Answer.objects.create(question=q13, text='append()', is_correct=True)
        Answer.objects.create(question=q13, text='insert()', is_correct=False)

        q14 = Question.objects.create(
            topic=topic5,
            text='Найди ошибку:\nmy_list = [1, 2, 3]\nmy_list.append(4)\nprint(my_list[3])',
            question_type='error',
            code_snippet='my_list = [1, 2, 3]\nmy_list.append(4)\nprint(my_list[3])',
            difficulty=1,
            explanation='Ошибки нет! Код корректен. my_list[3] вернёт 4.'
        )
        Answer.objects.create(question=q14, text='Ошибки нет, код корректен', is_correct=True)
        Answer.objects.create(question=q14, text='Строка 3: индекс 3 выходит за границы', is_correct=False)

        q15 = Question.objects.create(
            topic=topic5,
            text='Напиши код, который создаёт список чисел от 1 до 5',
            question_type='code',
            difficulty=1,
            explanation='my_list = [1, 2, 3, 4, 5]\n# или\nmy_list = list(range(1, 6))'
        )

        self.stdout.write(self.style.SUCCESS('✓ Загружено 5 тем и 15 вопросов'))
