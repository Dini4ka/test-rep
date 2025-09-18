from django.contrib.auth.models import User
from django.http import Http404
from django.shortcuts import render, redirect

from accounts.models import Profile, Friend
from .forms import ProfileForm


def user_account(request):
    return redirect('accounts:account_settings')


def account(request, username):
    if request.user.is_authenticated and request.user.username == username:
        return redirect('accounts:user_account')

    user = User.objects.get(username=username)
    profile, _ = Profile.objects.get_or_create(user=user)
    if Friend.objects.filter(user=request.user, users_friends=user, confirmed=True) | \
       Friend.objects.filter(user=user, users_friends=request.user, confirmed=True):
        is_friend = True
    else:
        is_friend = False

    users_friends1 = Friend.objects.filter(user=user, confirmed=True)
    users_friends2 = Friend.objects.filter(users_friends=user, confirmed=True)
    data = {
        'user': user,
        'profile': profile,
        'is_friend': is_friend,
        'friends1': users_friends1,
        'friends2': users_friends2,
    }

    return render(request, 'accounts/username.html', data)


def friends_request(request):
    not_confirmed_friends = Friend.objects.filter(user=request.user, confirmed=False)
    new_friend = Friend.objects.filter(users_friends=request.user, confirmed=False).count()
    data = {
        'not_confirmed_friends': not_confirmed_friends,
        'not_confirmed_friends_count': new_friend,
    }
    return render(request, 'accounts/friends_request.html', data)


def add_friend(request, username):
    try:
        user = User.objects.get(username=username)
    except Exception:
        raise Http404("Пользователь не найден")

    is_friend = (Friend.objects.filter(user=user, users_friends=user) |
                 Friend.objects.filter(user=request.user, users_friends=user))

    if not is_friend:
        friend = Friend(user=request.user, users_friends=user, confirmed=False)
        friend.save()
    return redirect('accounts:account', username=username)


def delete_friend(request, username):
    try:
        user = User.objects.get(username=username)
    except Exception:
        raise Http404("Пользователь не найден")

    friend = (Friend.objects.filter(user=user, users_friends=user) |
              Friend.objects.filter(user=request.user, users_friends=user))
    friend.delete()
    return redirect('accounts:account', username=username)


def account_settings(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('accounts:account_settings')
        else:
            print(form.errors)
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/account_settings.html', {'form': form, 'user': request.user})


def upload_avatar(request):
    new_file = request.FILES['avatar']
    profile = Profile.objects.get(user=request.user)
    profile.avatar = new_file
    profile.save()
    return redirect('accounts:account_settings')
