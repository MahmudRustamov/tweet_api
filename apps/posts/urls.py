from django.urls import path
from .views import accounts_view

app_name = 'posts'

urlpatterns = [
    path('accounts/', accounts_view, name='list')
]