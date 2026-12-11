from django import forms

from .models import Car


class CarForm(forms.ModelForm):
    """Една форма и за добавяне, и за редактиране."""

    class Meta:
        model = Car
        fields = ['brand', 'model_name', 'year', 'price']
