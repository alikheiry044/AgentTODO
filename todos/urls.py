
from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_create, name='todo_create'),
    path('completed/', views.todo_completed, name='todo_completed'),
    path('pending/', views.todo_pending, name='todo_pending'),
    path('edit/<int:pk>/', views.todo_edit, name='todo_edit'),
    path('delete/<int:pk>/', views.todo_delete, name='todo_delete'),
    path('toggle/<int:pk>/', views.todo_toggle, name='todo_toggle'),
]
