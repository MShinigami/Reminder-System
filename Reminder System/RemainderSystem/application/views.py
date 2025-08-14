from django.shortcuts import render, redirect ,get_object_or_404
from application.models import *
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from datetime import date, timedelta
from django.utils import timezone
from .forms import TaskForm


# Create your views here.
def home(request):
    
    return render(request, 'index.html')

def automated_reminders(request):
    
    return render(request, 'automated_reminders.html')

def personalized_notifications(request):
    
    return render(request, 'personalized_notifications.html')

def problem_statement(request):
    
    return render(request, 'problem_statement.html')

def recurring_events(request):
    
    return render(request, 'recurring_events.html')

def task_management(request):
    
    return render(request, 'task_management.html')

def s_events(request):
    
    return render(request, 'dashboard/s_events.html')

def login_form(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = User_table.objects.get(email=email)
            if password == user.password: # Or user.password == password if not hashed
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid credentials')
        except User_table.DoesNotExist:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login_form.html')  

def registration_form(request):
    
    if request.method == 'POST':
        n = request.POST.get('name')
        un = request.POST.get('username')
        em = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        gender = request.POST.get('gender')
        info=User_table(name=n, username=un, email=em, phone=phone, password=password, gender=gender)
        info.save()
        messages.success(request, 'Registration Successfull !!')
        
    return render(request, 'registration_form.html')


def dashboard(request):
    
    email = request.session.get('email')

    return render(request, 'dashboard/index.html', {'email':email})


@login_required
def view_tasks(request):
    tasks = Task.objects.filter(user=request.user)  # Only get current user's tasks
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user  # Assign current user
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('view_tasks')
    else:
        form = TaskForm()
    
    return render(request, 'dashboard/view_tasks.html', {
        'form': form,
        'tasks': tasks,
        'username': request.user.username
    })

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('view_tasks')
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'dashboard/edit_task.html', {'form': form})
# views.py
@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
    return redirect('view_tasks')

@require_POST
@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = True
    task.save()
    return redirect('view_tasks')

# views.py
@login_required
def index(request):
    # Get tasks for current user
    tasks = Task.objects.filter(user=request.user).order_by('-started_date')
    
    # Handle task completion
    if request.method == 'POST' and 'complete_task' in request.POST:
        task_id = request.POST.get('task_id')
        task = get_object_or_404(Task, id=task_id, user=request.user)
        task.completed = not task.completed  # Toggle status
        task.save()
        return redirect('index')
    
    return render(request, 'dashboard/index.html', {
        'tasks': tasks,
        'username': request.user.username
    })

@require_POST
@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = True
    task.save()
    messages.success(request, f'Task "{task.title}" marked as completed!')
    return redirect('index')