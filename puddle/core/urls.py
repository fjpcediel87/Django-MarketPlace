from django.urls import path, include
from django.contrib.auth import views as auth_views #step 51 (see Notebook)

from . import views
from .forms import LoginForm #step 51 (see Notebook)

app_name = 'core' #step 37 (see Notebook)

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('', views.index, name='index'), #step 14 (see Notebook)
    path('contact/', views.contact, name='contact'), #step 18 (see Notebook)
    path('signup/', views.signup, name='signup'), #step 47 (see Notebook)
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html', authentication_form=LoginForm), name='login'), #step 51 (see Notebook)
    
    #path('item/', include('item.urls')), #step 37 (see Notebook)
] 
