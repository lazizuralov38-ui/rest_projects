from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, task_list_view

# DRF routeri
router = DefaultRouter()
router.register(r'api/tasks', TaskViewSet, basename='task-api')

urlpatterns = [
    # Template sahifa uchun URL
    path('', task_list_view, name='task-list'),
    
    # DRF API URL'lari (masalan: /api/tasks/)
    path('', include(router.urls)),
]