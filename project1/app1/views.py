from django.shortcuts import render
from django.http import HttpResponse
from app1 import views
from .models import Datas

# Create your views here.
def home1(request):
    return render(request,'home1.html')
def about1(request):
    return render(request,'about1.html')
def ourexpertise1(request):
    return render(request,'ourexpertise1.html')
def career(request):
    return render(request,'career.html')
def blog(request):
    return render(request,'blog.html')

            # if request.method=="POST":
    #     name=request.POSt['name']
    #     email=request.POSt['email']
    #     phonenumber=request.POSt['phonenumber']
    #     textarea=request.POSt['textarea']
    #     Obj=Datas()
    #     Obj.name=name
    #     Obj.email=email
    #     Obj.phonenumber=phonenumber
    #     Obj.textarea=textarea
    #     Obj.save()