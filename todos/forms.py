
from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):

    class Meta:
        model = Todo
        fields = ['title', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title...',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write a description...',
                'rows': 3,
            }),
        }
