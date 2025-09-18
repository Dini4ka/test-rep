from django.shortcuts import render
from accounts.models import Profile

def home(request):
    context = {}
    if request.user.is_authenticated:
        profile, _ = Profile.objects.get_or_create(user=request.user)
        context['profile'] = profile
    return render(request, 'home.html', context)