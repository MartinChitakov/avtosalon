from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CarForm
from .models import Brand, Car


def car_list(request):
    """Начална страница: всички автомобили + търсене по модел (?q=...)."""
    query = request.GET.get('q', '').strip()
    # select_related зарежда и марките с една заявка към базата
    cars = Car.objects.select_related('brand')
    if query:
        # icontains = съдържа текста, без значение главни/малки букви
        cars = cars.filter(model_name__icontains=query)
    return render(request, 'cars/car_list.html', {'cars': cars, 'query': query})


def car_detail(request, id):
    """Детайли за един автомобил (404, ако не съществува)."""
    car = get_object_or_404(Car, id=id)
    return render(request, 'cars/car_detail.html', {'car': car})


def brand_detail(request, id):
    """Автомобилите от избрана марка."""
    brand = get_object_or_404(Brand, id=id)
    cars = brand.cars.select_related('brand')
    return render(request, 'cars/brand_detail.html', {'brand': brand, 'cars': cars})


def brand_list(request):
    """Всички марки и броят на автомобилите във всяка."""
    # annotate добавя към всяка марка поле car_count
    brands = Brand.objects.annotate(car_count=Count('cars')).order_by('name')
    return render(request, 'cars/brand_list.html', {'brands': brands})


def car_add(request):
    """Добавяне: GET показва празна форма, POST записва."""
    form = CarForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        car = form.save()
        return redirect('car_detail', id=car.id)
    return render(request, 'cars/car_form.html', {'form': form})


def car_edit(request, id):
    """Редактиране със същата форма, попълнена с данните на автомобила."""
    car = get_object_or_404(Car, id=id)
    form = CarForm(request.POST or None, instance=car)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('car_detail', id=car.id)
    return render(request, 'cars/car_form.html', {'form': form, 'car_id': id})


def car_delete(request, id):
    """GET показва потвърждение, само POST изтрива."""
    car = get_object_or_404(Car, id=id)
    if request.method == 'POST':
        car.delete()
        return redirect('car_list')
    return render(request, 'cars/car_confirm_delete.html', {'car': car})
