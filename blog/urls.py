from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, add_comment, register
from rest_framework.authtoken import views as drf_views

router = DefaultRouter()
router.register('posts', PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
    path('posts/<int:post_id>/comments/', add_comment, name='add_comment'),
    path('auth/register/', register, name='api_register'),
]
