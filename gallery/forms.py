from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Photo

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})

class PhotoUploadForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['image', 'title', 'description']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
     
        self.fields['image'].widget.attrs.update({'class': 'form-control'})
        self.fields['title'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Give your photo a title'
        })
        self.fields['description'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Add a description (optional)',
            'rows': 3
        })