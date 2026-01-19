from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewCreateAPIView

router = DefaultRouter()
router.register(r'movies', MovieViewSet, basename='movie')

urlpatterns = [
	path('', include(router.urls)),
	path('reviews/', ReviewCreateAPIView.as_view(), name='review-create'),
]