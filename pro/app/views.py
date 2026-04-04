from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

def home(request):
    return JsonResponse({"message":"Welcome to the library app"})

# Create your views here.
