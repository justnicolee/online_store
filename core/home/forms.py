from django import forms

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from django.contrib.auth.models import User

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))

    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))



class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    username = forms.CharField(widget=forms.TextInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))

    email = forms.CharField(widget=forms.EmailInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))

    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class' : 'bg-white rounded-xl p-2'
    }))

