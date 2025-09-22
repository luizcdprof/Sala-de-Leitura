from django import forms
from .models import Livro, Autor, Editora, Genero, Local

class LivroForm(forms.ModelForm):
    titulo = forms.CharField(label="Título", max_length=100)
    autor = forms.ModelChoiceField(queryset=Autor.objects.all(), label="Autor", required=False)
    editora = forms.ModelChoiceField(queryset=Editora.objects.all(), label="Editora", required=False)
    genero = forms.ModelChoiceField(queryset=Genero.objects.all(), label="Gênero", required=False)
    tombo = forms.CharField(label="Tombo", max_length=10)
    isbn = forms.CharField(label="ISBN", max_length=13)
    local = forms.ModelChoiceField(queryset=Local.objects.all(), label="Local", required=False)
    data_entrada = forms.DateField(
        label="Data de Entrada",
        widget=forms.DateInput(
            attrs={'type': 'date'},
            format='%Y-%m-%d'  # formato aceito pelo <input type="date">
        ),
        input_formats=['%Y-%m-%d']  # garante que o form valide nesse formato
    )
    status = forms.ChoiceField(
        choices=Livro.STATUS_CHOICES,
        label="Status",
        required=True
    )

    # Campos extras para cadastrar autor novo
    novo_autor_nome = forms.CharField(
        label="Nome do novo Autor",
        required=False
    )
    novo_autor_sobrenome = forms.CharField(
        label="Sobrenome do novo Autor",
        required=False
    )

    # Campo extra para cadastrar gênero novo
    novo_genero = forms.CharField(
        label="Novo Gênero",
        required=False,
        help_text="Preencha para cadastrar um novo gênero."
    )

    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'novo_autor_nome', 'novo_autor_sobrenome', 'editora', 'genero', 'novo_genero', 'tombo', 'exemplar', 'isbn', 'local', 'data_entrada', 'status']

    def clean(self):
        cleaned_data = super().clean()

        # Verifica se foi preenchido autor novo
        novo_nome = cleaned_data.get("novo_autor_nome")
        novo_sobrenome = cleaned_data.get("novo_autor_sobrenome")

        if novo_nome or novo_sobrenome:
            if not (novo_nome and novo_sobrenome):
                raise forms.ValidationError("Para cadastrar um novo autor, informe nome e sobrenome.")
            
            autor, created = Autor.objects.get_or_create(
                nome=novo_nome.strip(),
                sobrenome=novo_sobrenome.strip()
            )
            cleaned_data["autor"] = autor

        # Verifica gênero novo
        novo_genero = cleaned_data.get("novo_genero")
        if novo_genero:
            genero, created = Genero.objects.get_or_create(nome=novo_genero.strip())
            cleaned_data["genero"] = genero

        return cleaned_data