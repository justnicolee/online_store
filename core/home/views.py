from django.shortcuts import render, redirect
from django.contrib.auth import login

from item.models import Item, Category
from . forms import SignUpForm


def index(request):
    items = Item.objects.filter(is_sold=False)[0:9]
    categories = Category.objects.all()

    return render(request, 'home/index.html', {
        'items':items,
        'categories': categories,
    })

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()

#            return redirect('home:login')

    else:
        form = SignUpForm()
    


    return render(request, 'home/signup.html', {
        'form':form,
    })
