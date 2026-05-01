from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Material, Thread, Post

# --- Тесты моделей ---

class ModelTest(TestCase):
    def setUp(self):
        # Создаем тестового пользователя
        self.user = User.objects.create_user(username='testuser', password='password')

    def test_material_str(self):
        material = Material.objects.create(
            title="Урок 1", 
            material_type='file', 
            uploaded_by=self.user
        )
        self.assertEqual(str(material), "Урок 1")

    def test_thread_str(self):
        thread = Thread.objects.create(title="Общая тема", author=self.user)
        self.assertEqual(str(thread), "Общая тема")

    def test_post_str(self):
        thread = Thread.objects.create(title="Тема", author=self.user)
        post = Post.objects.create(thread=thread, author=self.user, content="Привет!")
        # Проверяем, что в строковом представлении есть имя автора
        self.assertIn("testuser", str(post))

# --- Тесты страниц (Views) ---

class ViewTest(TestCase):
    def test_forum_list_view(self):
        # Проверяем доступность страницы списка тем
        response = self.client.get(reverse('thread_list'))
        self.assertEqual(response.status_code, 200)

    def test_material_list_view(self):
        # Проверяем доступность страницы списка материалов
        response = self.client.get(reverse('material_list'))
        self.assertEqual(response.status_code, 200)