from django.shortcuts import render
from django.http import HttpResponse
from .models import posts



def post(request):
    return render(request, 'home.html')
def posts(request):
    return render(request, 'posts.html')

def about(request):
    return render(request, 'about.html')

# Create your views here.
