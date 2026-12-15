from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("", views.home, name="home"),
    path("api/health", views.health, name="health"),
    path("admin/", admin.site.urls),
]