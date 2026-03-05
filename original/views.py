from django.shortcuts import render
from .models import Cars, Books, Films, Fruits, Person

def home_page(request):
    return render(request, 'asosiy.html')

def cars(request):
    car = Cars.objects.all()
    context = {'car': car}
    return render(request, 'cars.html', context)

def car_detail(request, pk):
    cars = Cars.objects.get(id=pk)
    context = {'cars': cars}
    return render(request, 'car_detail.html', context)

def books(request):
    book = Books.objects.all()
    context = {
        'books': book
    }
    return render(request, 'books.html', context)

def book_detail(request, pk):
    book = Books.objects.get(id=pk)
    context = {'book': book}
    return render(request, 'book_detail.html', context)

def fruits(request):
    fruit = Fruits.objects.all()
    context = {'fruit': fruit}
    return render(request, 'fruits.html', context)

def fruit_detail(request, pk):
    fruit = Fruits.objects.get(id=pk)
    context = {'fruit': fruit}
    return render(request, 'fruit_detail.html', context)

def films(request):
    film = Films.objects.all()
    context = {'film': film}
    return render(request, 'films.html', context)

def film_detail(request, pk):
    film = Films.objects.get(id=pk)
    context = {'film': film}
    return render(request, 'film_detail.html', context)

def person(request):
    people = Person.objects.all()
    context = {'person': people}
    return render(request, 'person.html', context)

def person_detail(request, pk):
    person = Person.objects.get(id=pk)
    context = {'person': person}
    return render(request, 'person_detail.html', context)