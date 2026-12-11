from django.core.validators import MinValueValidator
from django.db import models


class Brand(models.Model):
    """Марка автомобил (категорията)."""
    name = models.CharField('Име', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Марка'
        verbose_name_plural = 'Марки'
        ordering = ['name']

    def __str__(self):
        return self.name


class Car(models.Model):
    """Автомобил (основният модел)."""
    model_name = models.CharField('Модел', max_length=100)
    year = models.IntegerField('Година', validators=[MinValueValidator(1886)])
    price = models.DecimalField('Цена (€)', max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0)])
    # Една марка има много автомобили. При изтриване на марка
    # се изтриват и нейните автомобили (CASCADE).
    brand = models.ForeignKey(Brand, verbose_name='Марка',
                              on_delete=models.CASCADE, related_name='cars')

    class Meta:
        verbose_name = 'Автомобил'
        verbose_name_plural = 'Автомобили'
        ordering = ['brand__name', 'model_name']

    def __str__(self):
        return f'{self.brand} {self.model_name} ({self.year})'
