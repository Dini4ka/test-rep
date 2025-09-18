from django.urls import path
from . import views

app_name = 'dialogs'

urlpatterns = [
    path('', views.dialogs, name='dialogs'),
]