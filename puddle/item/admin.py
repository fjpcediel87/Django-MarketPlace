from django.contrib import admin

from .models import Category, Item #step 28, 32 (see Notebook)

# Register your models here.
admin.site.register(Category) #step 28 (see Notebook)
admin.site.register(Item) #step 32 (see Notebook)