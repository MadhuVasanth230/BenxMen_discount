from django.shortcuts import render,redirect
from django.contrib import messages
from .models import User
import random,re 
# Create your views here.

def home(request):
    if request.method == "POST":
        name = request.POST["name"]
        phone = request.POST["phone"]
        if not re.match(r'^\d{10}$',phone):
            messages.error(request, f"Please enter valid 10 digit phone number ! {phone}")
            return render(request,'discount_form.html')
        
        if User.objects.filter(phone=phone).exists():
            messages.error(request, f"This phone number {phone } is already registered")
            return render(request, 'discount_form.html')
        discount = random.randint(5,40)
        User.objects.create(name = name, phone = phone, discount = discount)
        return render(request,'discount_page.html',{'name':name,'discount':discount})
    return render(request,'discount_form.html')

def users(request):
    users = User.objects.all()
    return render(request, 'user_list.html', {'users' : users})

