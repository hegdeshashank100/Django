from datetime import datetime
from home.models import Contact
from django.shortcuts import render,HttpResponse
from django.contrib import messages

# Create your views here.
def index(request):
    # return HttpResponse("This is Home page")
    context={
        "variable":"This is sent",
        }
    return render(request,"index.html",context)

def about(request):
    return render(request,"about.html")

def services(request):
    return render(request,"services.html")

def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone_number')
        desc=request.POST.get('description')
        contact = Contact(name=name,email=email,phone=phone,desc=desc,date=datetime.today())
        contact.save()
        messages.success(request, "Form submitted successfully! We will get back to you soon.")

    return render(request,"contactus.html")
