from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.


def home(request):
    # return HttpResponse("<h1 style='color:red'>Hello World</h1>")
    # return JsonResponse({"message": 'Welcome', "name":'Mahmoud', "age":26})
    return render(request, "home.html")


def about_us(request):
    return render(request, "about_us.html")

def contact_us(request):
    return render(request, "contact_us.html")