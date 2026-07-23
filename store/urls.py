from . import views
from django.urls import path

urlpatterns = [
    path('', views.store_view, name='store'),
]