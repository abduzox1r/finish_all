from django.contrib import admin
from .models import Cars, Books, Person, Films, Fruits
# Admin oynasi uchun


admin.site.register(Cars)
admin.site.register(Books)
admin.site.register(Person)
admin.site.register(Films)
admin.site.register(Fruits)
