from django import forms
from .models import Fedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Fedback
        fields = ['name', 'email', 'question']