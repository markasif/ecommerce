from django.shortcuts import render
from django.http import HttpResponse

def likes_view(request):
    return HttpResponse("Welcome to the Likes page!")
