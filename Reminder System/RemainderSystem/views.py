from django.shortcuts import render
from .models import Task  # Ensure Task model is imported

def dashboard_view(request):
    # Fetch tasks from the database
    tasks = Task.objects.all()  # Adjust the query as needed (e.g., filter by user)
    return render(request, 'dashboard/index.html', {'tasks': tasks})
