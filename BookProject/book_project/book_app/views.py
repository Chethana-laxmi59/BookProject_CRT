from django.http import HttpResponse
from django.shortcuts import render
from .models import UserModel
# Create your views here.py
def home_page(request):
    return render(request, 'home_page.html',{"range":range(0,10)})

def content_page(request):
    return render(request, 'content_page.html')

def profile_page(request):
    return render(request, 'profile_page.html',{"name":"Chethana","email":"Chethana@gmail.com","role":"admin",
                                                "user_data":
                                                  [
                                                      {"name":"Chethana","email":"Chethana@gmail.com"},
                                                      {"name":"Stephy","email":"Stephy@gmail.com"},
                                                      {"name":"Ruksana","email":"Ruksana@gmail.com"},
                                                      {"name":"Thanuja","email":"Thanuja@gmail.com"},
                                                ]
                                                })

def Marks(request):
    return render(request, 'Marks.html',{"marks":75,"role":"marks"})


def add_user(request):
    if request.method == "POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        data=UserModel.objects.create(name=name,email=email)
        return HttpResponse("User added successfully")
    return render(request, 'user_form.html')