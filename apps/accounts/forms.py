from django import forms
from django.contrib.auth.models import User
from .models import Profile


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(required=False, max_length=30, label='Имя')
    last_name = forms.CharField(required=False, max_length=30, label='Фамилия')
    email = forms.EmailField(required=False, label='Email')
    username = forms.CharField(required=False, max_length=50, label='Username')

    class Meta:
        model = Profile
        fields = ('avatar', 'city', 'birthday', 'gender')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email
            self.fields['username'].initial = self.instance.user.username

    def save(self, commit=True):
        profile = super().save(commit=False)
        if commit:
            profile.save()
            user = profile.user
            user.first_name = self.cleaned_data.get('first_name', user.first_name)
            user.last_name = self.cleaned_data.get('last_name', user.last_name)
            user.email = self.cleaned_data.get('email', user.email)
            user.username = self.cleaned_data.get('username', user.username)
            user.save()
        return profile


