from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class LoginForm(AuthenticationForm): #step 50 (see Notebook)

    username = forms.CharField(max_length=150, required=True,
                               widget=forms.TextInput(attrs={
                                   'autofocus': True,
                                   'placeholder': 'Username',
                                   'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'}),   
                               
                               help_text='Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.') #step 48 (see Notebook)
    password = forms.CharField(label='Password', help_text='Required. At least 8 characters.',widget=forms.PasswordInput(attrs={
        'placeholder': 'Password',
        'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500',
        'data-help': 'Required. At least 8 characters.' })#step 48 (see Notebook)}}),
        ) #step 48 (see Notebook)

class SignUpForm(UserCreationForm): #step 44 (see Notebook)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
    
    username = forms.CharField(max_length=150, required=True,
                               widget=forms.TextInput(attrs={
                                   'autofocus': True,
                                   'placeholder': 'Username',
                                   'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'}),   
                               
                               help_text='Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.') #step 48 (see Notebook)
    email = forms.EmailField(max_length=254,
                                widget=forms.EmailInput(attrs={
                                    'placeholder': 'Email@domain',
                                    'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'}), 
                             
                             help_text='Required. Inform a valid email address.') #step 44 (see Notebook)

    password1 = forms.CharField(label='Password', help_text='Required. At least 8 characters.',widget=forms.PasswordInput(attrs={
        'placeholder': 'Password',
        'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500',
        'data-help': 'Required. At least 8 characters.' })#step 48 (see Notebook)}}),
        ) #step 48 (see Notebook)
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput(attrs={
        'placeholder': 'Confirm Password',
        'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'}), 
        help_text='Required. Enter the same password as before, for verification.') #step 48 (see Notebook)
    