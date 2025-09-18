from django.shortcuts import render

def dialogs(request):
    return render(request, 'dialogs/dialogs.html')
