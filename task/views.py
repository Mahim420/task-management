from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(req):
    return HttpResponse("Welcome to the task management system")

def contact(request):
    return HttpResponse("<h1 style='color:red'>This is contact page</h1>")

def show_task(req):
    return HttpResponse("This is show Task page")

def show_specific_task(req,id):
    return HttpResponse(f"This is dynamic url pages {id}")