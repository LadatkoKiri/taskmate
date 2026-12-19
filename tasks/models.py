from django.db import models


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "Не розпочато"
        IN_PROGRESS = "in_progress", "У процесі"
        DONE = "done", "Виконано"

    class Priority(models.TextChoices):
        LOW = "low", "Низький"
        MEDIUM = "medium", "Середній"
        HIGH = "high", "Високий"

    title = models.CharField("Назва", max_length=180)
    description = models.TextField("Опис", blank=True)
    due_date = models.DateField("Термін виконання", blank=True, null=True)
    status = models.CharField(
        "Статус", max_length=20, choices=Status.choices, default=Status.TODO
    )
    priority = models.CharField(
        "Пріоритет", max_length=10, choices=Priority.choices, default=Priority.MEDIUM
    )
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        ordering = ["status", "due_date", "-created_at"]
        verbose_name = "Завдання"
        verbose_name_plural = "Завдання"

    def __str__(self):
        return self.title
