from django.urls import path, include
from tech.views import index, members
urlpatterns = [
    path('', index, name='index'),
    path('members/', members, name='members'),
]