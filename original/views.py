from django.shortcuts import render
from .models import Cars, Books, Films, Fruits, Person


# Create your views here.


def home_page(request):
    context = {}
    return render(request, 'asosiy.html', context)

def cars(request):
    car = Cars.objects.first()
    context = {
        'car': car
    }
    return render(request, 'cars.html', context)



def books(request):
    books = Books.objects.all()
    context = {
        'books': books
    }
    return render(request, 'books.html', context)

def book_detail(request, pk):
    book = Books.objects.get(id=pk)
    print(book)
    context ={
        'book':book
    }
    return render(request, 'book_detail.html', context)

def person(request):
    odam= Person.objects.first()
    context = {
        'person': odam
    }
    return render(request, 'person.html', context)

def films(request):
    film= Films.objects.first()
    context = {
        'films': film
    }
    return render(request, 'films.html', context)


def fruits(request):
    meva= Fruits.objects.first()
    context = {
        'fruits': meva
    }
    return render(request, 'fruits.html', context)