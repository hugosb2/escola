from django.db import models


class Livro(models.Model):
    codigo = models.CharField(max_length=20, primary_key=True)
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    ano = models.IntegerField()

    def __str__(self):
        return self.titulo
