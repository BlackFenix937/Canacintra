from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from core.models import Publicacion, Fotoportada
from django.contrib.auth import get_user_model
from django.utils import timezone
import os
from django.conf import settings



class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Usuario',
            'autocomplete': 'off',
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña',
            'autocomplete': 'off',
        })
    )

class CustomRegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Correo electrónico',
            'autocomplete': 'off',
        })
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Usuario',
            'autocomplete': 'off',
        })
    )
    password1 = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña',
            'autocomplete': 'off',
        })
    )
    password2 = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Repetir contraseña',
            'autocomplete': 'off',
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este correo electrónico ya está registrado.")
        return email
    
class PublicacionForm(forms.ModelForm):
    nueva_foto_portada = forms.FileField(required=False, label="Nueva Foto de Portada")

    class Meta:
        model = Publicacion
        fields = [
            'titulo',
            'resumen',
            'contenido',
            'fk_foto_portada',  # Archivo relacionado, si tienes otro archivo
            'fk_categoria',
        ]
        widgets = {
            'contenido': forms.Textarea(attrs={'id': 'id_contenido'}),
        }
        labels = {
            'fk_categoria': 'Categoría',
            'fk_foto_portada': 'Archivo relacionado',
        }

    def clean_nueva_foto_portada(self):
        file = self.cleaned_data.get('nueva_foto_portada')
        if file:
            if not file.content_type.startswith('image/'):
                raise forms.ValidationError('El archivo debe ser una imagen.')
        return file

    def save(self, commit=True, user=None):
        publicacion = super().save(commit=False)
        # Nota: no guardamos foto portada aquí porque la manejamos en la vista

        if commit:
            publicacion.save()
        return publicacion
    

User = get_user_model()

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']