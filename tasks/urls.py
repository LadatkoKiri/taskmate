from django.urls import path
from .views import (
    TaskListAPIView, task_create, task_delete,
    task_detail, task_list, task_update,
)

urlpatterns = [
    path("", task_list, name="task-list"),
    path("tasks/new/", task_create, name="task-create"),
    path("tasks/<int:pk>/", task_detail, name="task-detail"),
    path("tasks/<int:pk>/edit/", task_update, name="task-update"),
    path("tasks/<int:pk>/delete/", task_delete, name="task-delete"),
    path("api/tasks/", TaskListAPIView.as_view(), name="api-task-list"),
]
