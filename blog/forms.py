from . models import *
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'body', 'image', 'timetoread']


class CustomCreationFrom(UserCreationForm):
    email = forms.EmailField(required=False)
    image = forms.ImageField(required=False, label='profile image')

    class meta:
        model = User
        field = ['username', 'email', 'password1', 'password2', 'image']

        def save(self, commit=True):
            user = super().save(commit=False)
            user.email = self.cleaned_data['email']
            if commit:
                user.save()
                if self.cleaned_data.get('image'):
                    user.profile.image = self.cleaned_data['image']
                    user.profile.save()
            return user 
        