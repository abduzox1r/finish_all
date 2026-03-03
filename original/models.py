from django.db import models

# Create your models here.

class Cars(models.Model):
    nomi= models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    narxi= models.IntegerField()
    def __str__(self):
        return self.nomi

class Books(models.Model):
    nomi= models.CharField(max_length=100)
    muallifi= models.CharField(max_length=100)
    narxi=models.CharField(max_length=100)
    pages= models.IntegerField()
    def __str__(self):
        return self.nomi

class Person(models.Model):
    Ism_familya= models.CharField(max_length=100)
    Ochestva= models.CharField(max_length=100)
    yoshi= models.IntegerField()
    def __str__(self):
        return self.Ism_familya

class Films(models.Model):
    nomi = models.CharField(max_length=100)
    muallifi = models.CharField(max_length=100)
    since_year = models.IntegerField()
    prosmotr= models.IntegerField()
    def __str__(self):
        return self.nomi

class Fruits(models.Model):
    nomi= models.CharField(max_length=100)
    rangi= models.CharField(max_length=100)
    foydasi= models.CharField(max_length=100)
    sanasi= models.CharField(max_length=100)

    def __str__(self):
        return self.nomi