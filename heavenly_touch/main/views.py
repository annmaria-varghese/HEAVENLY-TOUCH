from django.shortcuts import render, redirect
from .models import Service, Portfolio, Contact
from .models import Portfolio


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

def portfolio(request):
    items = Portfolio.objects.all()
    return render(request, 'portfolio.html', {'items': items})


def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )
        return redirect('/contact/')

    return render(request, 'contact.html')