from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('friends_request/', views.friends_request, name='friends_request'),
    path('account_settings/', views.account_settings, name='account_settings'),
    path('upload_avatar', views.upload_avatar, name='upload_avatar'),
    path('<str:username>/', views.account, name='account'),
    path('delete_friend/<str:username>/', views.delete_friend, name='delete_friend'),
    path('<str:username>/add_friend/', views.add_friend, name='add_friend'),
]