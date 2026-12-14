from django.db import models

class Professor(models.Model):
    siape = models.CharField(max_length=20, primary_key=True)
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    formacao = models.CharField(max_length=100)
    disciplina = models.CharField(max_length=100)

    def __str__(self):
        return self.nome