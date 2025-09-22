from django.contrib import admin
from .models import Livro, Autor, Editora, Genero, Local

class LivroAdmin(admin.ModelAdmin):
    ordering = ['titulo']

# Register your models here.
admin.site.register(Livro, LivroAdmin)
admin.site.register(Autor)
admin.site.register(Editora)
admin.site.register(Genero)
admin.site.register(Local)