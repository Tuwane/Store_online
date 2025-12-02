from django.urls import path 
from . import views


app_name = 'iceheavem'


urlpatterns = [
    path('', views.menu_view, name='menu' )
]
