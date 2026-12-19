from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date", "priority", "status"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Наприклад, підготуватися до уроку"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "Додай деталі завдання"}),
            "due_date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("Вкажи назву завдання.")
        return title
