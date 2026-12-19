from django.shortcuts import get_object_or_404, redirect, render
from rest_framework.generics import ListAPIView

from .forms import TaskForm
from .models import Task
from .serializers import TaskSerializer


def task_list(request):
    tasks = Task.objects.all()
    status = request.GET.get("status")
    if status in Task.Status.values:
        tasks = tasks.filter(status=status)
    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "selected_status": status or "",
        "status_choices": Task.Status.choices,
    })


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        return redirect("task-detail", pk=task.pk)
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Нове завдання"})


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        return redirect("task-detail", pk=task.pk)
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "Редагувати завдання"})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task-list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})


class TaskListAPIView(ListAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
