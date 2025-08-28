from django.shortcuts import render

# Create your views here.
from django.contrib import admin
from django.urls import path
from todo import views  # import view directly

urlpatterns = [
    path('admin/', admin.site.urls),
      # direct view call
]

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def home(request):
    tasks = Task.objects.order_by('-created_at')
    if request.method == 'POST':
        title = request.POST.get('title','').strip()
        if title:
            Task.objects.create(title=title)
        return redirect('home')
    return render(request, 'home.html', {'tasks': tasks})

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')

def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('home')

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title','').strip()
        if title:
            task.title = title
            task.save()
        return redirect('home')
    return render(request, 'edit.html', {'task': task})

