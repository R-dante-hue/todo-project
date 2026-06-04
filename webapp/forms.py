from django import forms
from .models import Task, STATUS_CHOICES


class TaskForm(forms.Form):
    description = forms.CharField(
        label='Описание',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        required=True
    )
    detailed_description = forms.CharField(
        label='Подробное описание',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        required=False
    )
    status = forms.ChoiceField(
        label='Статус',
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        initial='new'
    )
    due_date = forms.DateField(
        label='Дата выполнения',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'YYYY-mm-dd'}),
        required=False
    )