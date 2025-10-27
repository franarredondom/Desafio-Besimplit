from django.test import TestCase
from django.urls import reverse
from tasks.models import Task

class TaskModelTest(TestCase):
    def test_create_task(self):
        task = Task.objects.create(title="Test tarea", description="Prueba básica")
        self.assertEqual(task.title, "Test tarea")
        self.assertFalse(task.completed)

class TaskApiTest(TestCase):
    def test_api_list_tasks(self):
        url = reverse('task-list')  # usa el nombre del route DRF
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
