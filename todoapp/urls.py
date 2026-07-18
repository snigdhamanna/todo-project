# todoapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('add/', views.task_add, name='task_add'),
    path('<int:id>/', views.task_detail, name='task_detail'),
    path('<int:id>/edit/', views.task_edit, name='task_edit'),
    path('<int:id>/delete/', views.task_delete, name='task_delete'),
    path('signup/', views.signup, name='signup'),  # <-- new
]