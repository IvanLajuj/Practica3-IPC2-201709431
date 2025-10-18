from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('productos/<str:product_id>/', views.product_detail, name='product_detail'),
    path('create/', views.product_create, name='product_create'),
    path('edit/<str:product_id>/', views.product_update, name='product_update'),
    path('delete/<str:product_id>/', views.product_delete, name='product_delete'),
]
