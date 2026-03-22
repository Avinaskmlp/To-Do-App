from django import forms
from .models import Task
from django.contrib.auth.models import User

class RegistrationForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password','first_name','last_name']
        widgets={
            "username":forms.TextInput(attrs={'class':'form-control'}),
            "email":forms.EmailInput(attrs={'class':'form-control'}),
            "password":forms.PasswordInput(attrs={'class':'form-control'}),     
            "first_name":forms.TextInput(attrs={'class':'form-control'}),
            "last_name":forms.TextInput(attrs={'class':'form-control'}),
        }

class LoginForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["username","password"]
        widgets={
            "username":forms.TextInput(attrs={'class':'form-control'}),
            "password":forms.PasswordInput(attrs={'class':'form-control'}),
        }

class TaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields=['title','description','status']
        widgets={
            "title":forms.TextInput(attrs={'class':'form-control'}),
            "description":forms.Textarea(attrs={'class':'form-control'}),
            "status":forms.Select(attrs={'class':'form-control'}),
        }

class UpdateTaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields=['title','description','status']
        widgets={
            "title":forms.TextInput(attrs={'class':'form-control'}),
            "description":forms.Textarea(attrs={'class':'form-control'}),
            "status":forms.Select(attrs={'class':'form-control'}),
        }