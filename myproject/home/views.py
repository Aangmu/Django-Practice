from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

def home(request):
    return HttpResponse("Hello! Welcome to my Django website.")

def hello_world(request):
    return HttpResponse("Hello world")

class Hello(View):
    def get(self, request):
        return HttpResponse("Hello User")