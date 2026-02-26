from django.urls import path

from . import views

app_name = 'dashboard' #step 59 (see Notebook)

urlpatterns = [
    path('', views.index, name='index'), #step 59 (see Notebook)   
    
]