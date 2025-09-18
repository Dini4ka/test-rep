from django.contrib.auth import authenticate, login as django_login, logout as django_logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from accounts.models import Profile
from .forms import UserRegistrationForm

def registration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)

        username = request.POST['username']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if User.objects.filter(username=username).exists():
            form.add_error('username', 'Пользователь с таким username уже существует')
            context = {
                'form': form,
            }
            return render(request, 'registration/registration.html', context)

        if User.objects.filter(email=email).exists():
            form.add_error('email', 'Пользователь с такой почтой уже существует')
            context = {
                'form': form,
            }
            return render(request, 'registration/registration.html', context)

        if password1 != password2:
            form.add_error('password1', 'Пароли не совпадают')
            context = {
                'form': form,
            }
            return render(request, 'registration/registration.html', context)

        if form.is_valid():
            user = form.save()

            user.username = username
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            profile = Profile(user=user)
            profile.save()

            auth_user = authenticate(request, username=username, password=password1)
            if auth_user is not None:
                django_login(request, auth_user)

            return redirect('home')

        # form is invalid: re-render with errors
        context = {
            'form': form,
        }
        return render(request, 'registration/registration.html', context)

    else:
        form = UserRegistrationForm()
        context = {
            'form': form,
        }
        return render(request, 'registration/registration.html', context)


