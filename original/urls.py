from django.urls import path
from .views import home_page, cars, car_detail, books, book_detail, person, person_detail, films, film_detail, fruits, fruit_detail

urlpatterns = [
    path('', home_page, name='home_page'),
    path('cars/', cars, name='cars'),
    path('cars/<int:pk>/', car_detail, name='car_detail'),
    path('books/', books, name='books'),
    path('books/<int:pk>/', book_detail, name='book_detail'),
    path('fruits/', fruits, name='fruits'),
    path('fruits/<int:pk>/', fruit_detail, name='fruit_detail'),
    path('films/', films, name='films'),
    path('films/<int:pk>/', film_detail, name='film_detail'),
    path('person/', person, name='person'),
    path('person/<int:pk>/', person_detail, name='person_detail'),
]