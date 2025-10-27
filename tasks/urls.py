from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/tasks', views.TaskViewSet, basename='task')

urlpatterns = [
    path('', views.index, name='task_index'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/row/<int:pk>/', views.task_row, name='task_row'),
    path('tasks/<int:pk>/toggle/', views.task_toggle, name='task_toggle'),
    path('tasks/<int:pk>/edit/', views.task_edit, name='task_edit'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),



    # API DRF
    path('', include(router.urls)),
]
