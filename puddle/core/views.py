from django.shortcuts import render, redirect

from item.models import Category, Item #step 35 (see Notebook)

from .forms import SignUpForm #step 45 (see Notebook)

# Create your views here.
def index(request):
    items = Item.objects.filter(is_sold=False)[0:6] #step 35 (see Notebook)
    categories = Category.objects.all() #step 35 (see Notebook)
    return render(request, 'core/index.html', 
                  {'items': items,
                    'categories': categories}) #step 35 (see Notebook)

def contact(request):
    return render(request, 'core/contact.html')

def signup(request): #step 45 (see Notebook)
    if request.method == 'POST': #step 49 (see Notebook)
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/') #step 49 (see Notebook)
        else:
            return render(request, 'core/signup.html', {'form': form})
    else:
        form = SignUpForm() #step 49 (see Notebook)
        #return render(request, 'core/signup.html', {'form': form})
    form = SignUpForm()
    return render(request, 'core/signup.html', {'form': form})