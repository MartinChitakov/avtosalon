from django.urls import path

from . import views

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('car/<int:id>/', views.car_detail, name='car_detail'),
    path('brand/<int:id>/', views.brand_detail, name='brand_detail'),
    path('brands/', views.brand_list, name='brand_list'),
    path('add/', views.car_add, name='car_add'),
    path('car/<int:id>/edit/', views.car_edit, name='car_edit'),
    path('car/<int:id>/delete/', views.car_delete, name='car_delete'),
]
