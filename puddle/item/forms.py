from django import forms
from .models import Item

class NewItemForm(forms.ModelForm): #step 57 (see Notebook)
    class Meta:
        model = Item
        fields = ('name', 'description', 'price', 'category', 'image')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'description': forms.Textarea(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'price': forms.NumberInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'category': forms.Select(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'image': forms.ClearableFileInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
        } #step 58 (see Notebook)

class EditItemForm(forms.ModelForm): #step 57 (see Notebook)
    class Meta:
        model = Item
        fields = ('name', 'description', 'price', 'image', 'is_sold')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'description': forms.Textarea(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'price': forms.NumberInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
            'image': forms.ClearableFileInput(attrs={'class': 'w-full border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-500'}),
        } #step 58 (see Notebook)  