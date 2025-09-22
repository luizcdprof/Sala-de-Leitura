from django.db import models
from django.utils.text import slugify

# Create your models here.
class Local(models.Model):
    estante = models.CharField(max_length=3, blank=False, null=False)
    prateleira = models.CharField(max_length=3, blank=False, null=False)

    def __str__(self):
        return f'{self.estante}{self.prateleira}'

class Editora(models.Model):
    nome = models.CharField(max_length=50, blank=False, null=False)
    slug = models.SlugField(max_length=50, unique=True, blank=False, null=False)

    def __str__(self):
        return self.nome

class Genero(models.Model):
    nome = models.CharField(max_length=50, blank=False, null=False)
    slug = models.SlugField(max_length=50, unique=True, blank=False, null=False)

    def save(self, *args, **kwargs):
        # Só gera slug se ainda não existir
        if not self.slug:
            self.slug = slugify(self.nome)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome

class Autor(models.Model):
    nome = models.CharField(max_length=50, blank=False, null=False)
    sobrenome = models.CharField(max_length=50, blank=False, null=False)

    def __str__(self):
        return f'{self.sobrenome}, {self.nome}'

class Livro(models.Model):
    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('emprestado', 'Emprestado'),
        ('reservado', 'Reservado'),
        ('perdido', 'Perdido'),
    ]
    titulo = models.CharField(max_length=100, blank=False, null=False)
    imagem = models.ImageField(upload_to='livros/', blank=True, null=True)
    autor = models.ForeignKey(Autor, on_delete=models.SET_NULL, blank=True, null=True)
    editora = models.ForeignKey(Editora, on_delete=models.SET_NULL, blank=True, null=True)
    genero = models.ForeignKey(Genero, on_delete=models.SET_NULL, blank=True, null=True)
    tombo = models.CharField(max_length=10, unique=True, blank=True, null=True)
    exemplar = models.CharField(max_length=3, blank=True, null=True)
    isbn = models.CharField(max_length=13, unique=True, blank=True, null=True)
    local = models.ForeignKey(Local, on_delete=models.SET_NULL, blank=True, null=True)
    data_entrada = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='disponivel')

    def __str__(self):
        return self.titulo