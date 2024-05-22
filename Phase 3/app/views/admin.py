from django.shortcuts import render, redirect
from app.models import Task
from app.forms.admin import TaskForm, SearchForm

def adminAllTasks(request):
  if not request.user.is_authenticated:
    return redirect('login')
  
  if not request.user.is_staff:
    return redirect('home')
  
  if request.method == 'POST':
    form = SearchForm(request.POST)
    books = form.get_search_results()
  else:
    form = SearchForm()
    books = Task.objects.all()
  
  return render(request, 'adminAllTasks.html', {'form': form })

def add_task(request):
  if not request.user.is_authenticated:
    return redirect('login')
  
  if not request.user.is_staff:
    return redirect('home')
  
  if request.method == 'POST':
    form = TaskForm(request.POST, request.FILES)
    if form.is_valid():
      form.save()
      return redirect('adminAllTasks')
  else:
    form = TaskForm()
  
  return render(request, 'add_task.html', { 'form': form })

