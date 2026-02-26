from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required #step 56 (see Notebook)
from django.db.models import Q #after creating the search form in step...(see Notebook)

from .models import Item, Category #step 36 (see Notebook)
from .forms import NewItemForm, EditItemForm #step 57 (see Notebook)

# Create your views here.
@login_required #step 56 (see Notebook)
def new(request): #step 57 (see Notebook)
    if request.method == 'POST': #step 56 (see Notebook)
        form = NewItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = request.user
            item.save()
            return redirect('item:detail', item_id=item.id)
        else:
            return render(request, 'item/form.html', {'form': form, 'title': 'New Item'})
    else:
        form = NewItemForm() #step 57 (see Notebook)
    return render(request, 'item/form.html', {'form': form, 'title': 'New Item'}) #step 57 (see Notebook)

@login_required #step 56 (see Notebook)
def edit(request, item_id): #step 57 (see Notebook)
    item = get_object_or_404(Item, id=item_id, created_by=request.user) #step 60 (see Notebook)
    if request.method == 'POST': #step 56 (see Notebook)
        form = EditItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            
            item.save()
            return redirect('item:detail', item_id=item.id)
        else:
            return render(request, 'item/form.html', {'form': form, 'title': 'Edit Item'})
    else:
        form = EditItemForm(instance=item) #step 57 (see Notebook)
    return render(request, 'item/form.html', {'form': form, 'title': 'Edit Item'}) #step 57 (see Notebook)

def items(request): #step 36 (see Notebook)
    query = request.GET.get('query', '') #step 41 (see Notebook)
    category_id = request.GET.get('category', 0) #step 41 (see Notebook)
    categories = Category.objects.all() #step 41 (see Notebook)
    items = Item.objects.filter(is_sold=False) #step 36 (see Notebook)
    if category_id:
        items = items.filter(category_id=category_id) #step 41 (see Notebook)
    
    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query) ) #step 41 (see Notebook)
    
    return render(request, 'item/items.html', 
                  {'items': items, 'query': query, 'categories': categories, 'category_id': int(category_id)}) #step 41 (see Notebook)

def detail(request, item_id): #step 37 (see Notebook)
    item = get_object_or_404(Item, id=item_id) #step 37 (see Notebook)
    related_items = Item.objects.filter(category=item.category, is_sold=False).exclude(id=item_id)[0:3] #step 42 (see Notebook)
    return render(request, 'item/detail.html', 
                  {'item': item, 'related_items': related_items})

@login_required #step 60 (see Notebook)
def delete(request, item_id):
    item = get_object_or_404(Item, id=item_id, created_by=request.user) #step 60 (see Notebook)
    item.delete() #step 60 (see Notebook)
    return redirect('dashboard:index') #step 60 (see Notebook)
