from django.shortcuts import render,redirect
from .models import Task
from .forms import RegistrationForm,LoginForm,TaskForm,UpdateTaskForm
from django.contrib import messages
from django.views import View
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.views.decorators.cache import never_cache
from django.utils.decorators import method_decorator


# Create your views here.
class UserRegisterView(View):
    def get(self,request):
        form=RegistrationForm()
        return render(request,'register.html',{'form':form})
    def post(self,request):
        form=RegistrationForm(request.POST)
        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)
            messages.success(request,"Registration successful")
            return redirect("login_view")

        else:
            messages.success(request,"User already exisit")
            return redirect("register_view")
        

class UserLoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,'login.html',{'form':form})
    
    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            messages.success(request,"login sucessful")
            return redirect("home_view")
        else:
            messages.error(request,"Invalid user")
            return redirect("login_view")

@method_decorator(never_cache, name='dispatch')
class HomeView(View):
    def get(self,request):
        if request.user.is_authenticated:
            tasks=Task.objects.filter(user=request.user)
            return render(request,'index.html',{'tasks':tasks})
        else:
            messages.error(request,"Please login to view your tasks")
            return redirect("login_view")


class TodoCreateView(View):
    def get(self,request):
        form=TaskForm()
        return render(request,'todo_create.html',{'form':form})

    def post(self,request):
        form=TaskForm(request.POST)
        user=request.user
        if form.is_valid():
            print(form.cleaned_data)
            Task.objects.create(**form.cleaned_data,user=user)
            return redirect("home_view")
        
class LogoutView(View):
    def get(self,request):
        logout(request)
        messages.success(request,"Logout successful")
        return redirect('login_view')

class TaskDeleteView(View):
    def get(self,request,*args,**kwargs):
        todo=Task.objects.get(id=kwargs.get("id"))
        todo.delete()
        messages.success(request,"Task deleted successfully")
        return  redirect("home_view")


class TaskUpdateView(View):
    def get(self,request,*args,**kwargs):
        todo=Task.objects.get(id=kwargs.get("id"))
        form=UpdateTaskForm(instance=todo)
        return render(request,'task_update.html',{"form":form})
    def post(self,request,*args,**kwargs):
        todo=Task.objects.get(id=kwargs.get("id"))
        title=request.POST.get("title")
        description=request.POST.get("description")
        status=request.POST.get("status")
        todo.title=title
        todo.description=description
        todo.status=status  
        todo.save() 
        messages.success(request,"Task Status Updated")
        return redirect('home_view')
        
        
    