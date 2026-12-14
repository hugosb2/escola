from django.db import models

# Create your models here

class Disciplina(models.Model):
    codigo = models.CharField(max_length=10, primary_key=True)
    nome = models.CharField(max_length=100)
    def __str__(self):
        return self.nome