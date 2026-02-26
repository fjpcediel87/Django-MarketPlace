from django.urls import path

from . import views

app_name = 'item' #step 37 (see Notebook)

urlpatterns = [
    path('', views.items, name='items'), #step 36 (see Notebook)
    path('new/', views.new, name='new'), #step 57 (see Notebook)
    path('<int:item_id>/', views.detail, name='detail'), #step 37 (see Notebook)
    path('<int:item_id>/delete/', views.delete, name='delete'), #step 60 (see Notebook)
    path('<int:item_id>/edit/', views.edit, name='edit'), #step 57 (see Notebook)
]