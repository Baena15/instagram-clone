from django import forms
from django.contrib.auth.models import User
from users.models import Perfil


class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ["foto", "biografia", "sitio_web"]
        widgets = {
            "biografia": forms.Textarea(attrs={"rows": 3, "class": "ig-input"}),
            "sitio_web": forms.URLInput(attrs={"class": "ig-input"}),
        }


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "ig-input"}),
            "first_name": forms.TextInput(attrs={"class": "ig-input"}),
            "last_name": forms.TextInput(attrs={"class": "ig-input"}),
            "email": forms.EmailInput(attrs={"class": "ig-input"}),
        }
