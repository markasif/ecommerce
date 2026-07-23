
from django.urls import path
from . import views

urlpatterns = [
    path('', views.playground_view, name='playground'),
]