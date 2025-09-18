from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.http import HttpResponse

class UserRegistrationForm(UserCreationForm):
    username = forms.CharField(label='Username', min_length=3, max_length=50)
    first_name = forms.CharField(label='First Name', min_length=3, max_length=50)
    last_name = forms.CharField(label='Last Name', min_length=3, max_length=50)
    email = forms.EmailField(label='Email Address')

    field_order = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super(UserRegistrationForm, self).__init__(*args, **kwargs)

        self.fields['email'].help_text = 'Введите e-mail'
        self.fields['username'].help_text = 'Введите username'

        self.fields['first_name'].help_text = 'Введите имя'
        self.fields['last_name'].help_text = 'Введите фамилию'

        self.fields['password1'].help_text = 'Придумайте пароль'
        self.fields['password2'].help_text = 'Подтвердите пароль'

        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['first_name'].widget.attrs['class'] = 'form-control'
        self.fields['last_name'].widget.attrs['class'] = 'form-control'
        self.fields['email'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['class'] = 'form-control'





