# File: backend/api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AttendeeViewSet

# Membuat Router otomatis untuk API
router = DefaultRouter()
router.register(r'attendees', AttendeeViewSet)

urlpatterns = [
    # Semua URL dari router dimasukkan ke sini
    path('', include(router.urls)),
]