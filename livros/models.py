from django.db import models

class Livro(models.Model):
    nome = models.CharField(max_length=200)
    autor = models.CharField(max_length=200)
    genero = models.CharField(max_length=200)
    ano = models.IntegerField()
    editora = models.CharField(max_length=200)
    isbn = models.CharField(max_length=200)

    def __str__(self):
            return self.nome
