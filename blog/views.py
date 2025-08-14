from django.shortcuts import render, redirect
from django.http import HttpResponse
from . models import Blog
from . forms import BlogForm
# Create your views here.
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserCreationForm


def index(request):
    myblog = Blog.objects.all()

    context ={
        'myblog': myblog
    }
    return render(request, 'index.html', context)

def fullgist(request, pk):
    gist = Blog.objects.get(id=pk)

    context= {
        'gist':gist
    }

    return render(request, 'fullgist.html', context)

def otherpage(request):
    return render(request, 'otherpage.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        
    else:
        messages.error(request, "Invalid username or password")
    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

def create_blog(request):
    form = BlogForm()
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            messages.success(request, "Blog created successfully")
            return redirect('fullgist', pk=blog.pk)
        else:
            messages.error(request, "please correct the errors")
    return render(request, 'createblog.html', {'form':form})


def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
        else:
            messages.error(request, "Please fix the error bellow")
    else:
        form = UserCreationForm()
        return render(request, 'register.html', {'form':form})