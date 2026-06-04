from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list_view, name='task_list'),
    path('task/<int:pk>/', views.task_detail_view, name='task_detail'),
    path('task/create/', views.task_create_view, name='task_create'),
    path('task/<int:pk>/edit/', views.task_edit_view, name='task_edit'),
    path('task/<int:pk>/delete/', views.task_delete_view, name='task_delete'),
    path('task/mass-delete/', views.task_mass_delete_view, name='task_mass_delete'),

    path('products/', views.products_view, name='products'),
    path('products/<int:pk>/', views.product_view, name='product_detail'),
    path('products/add/', views.product_add_view, name='product_add'),
    path('products/<int:pk>/edit/', views.product_edit_view, name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete_view, name='product_delete'),
    path('categories/', views.categories_view, name='categories'),
    path('categories/add/', views.category_add_view, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit_view, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete_view, name='category_delete'),
]