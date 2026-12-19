from django.test import TestCase
from rest_framework.test import APIClient
from .models import Task


class TaskMateTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title="Підготувати презентацію",
            description="Зробити слайди для уроку.",
            status=Task.Status.TODO,
            priority=Task.Priority.HIGH,
        )

    def test_home_page_shows_task(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Підготувати презентацію")

    def test_task_detail_page(self):
        response = self.client.get(f"/tasks/{self.task.pk}/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Зробити слайди")

    def test_task_creation_page(self):
        response = self.client.get("/tasks/new/")
        self.assertEqual(response.status_code, 200)

    def test_api_returns_tasks(self):
        response = APIClient().get("/api/tasks/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]["title"], "Підготувати презентацію")
