from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required #step 60 (see Notebook)   

# Create your views here.
from item.models import Item #step 60 (see Notebook)

@login_required #step 60 (see Notebook)
def index(request): 
    items = Item.objects.filter(created_by=request.user) #step 60 (see Notebook)
    return render(request, 'dashboard/index.html', {'items': items}) #step 60 (see Notebook)    


