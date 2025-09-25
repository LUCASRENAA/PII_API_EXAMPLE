from django.db import models

# Create your models here.


class Pessoa(models.Model):
    idade = models.IntegerField()
    altura = models.DecimalField(max_digits=10, decimal_places=5, default=0)
    peso = models.DecimalField(max_digits=10, decimal_places=5, default=0)
    nome= models.CharField(max_length=50)
    cpf =models.CharField(max_length=50)