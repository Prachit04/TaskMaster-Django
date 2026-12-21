from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from .forms import TaskForm, RegisterForm
from .models import Task

@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', 'all')
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if status == 'pending':
        tasks = tasks.filter(completed=False)
    elif status == 'completed':
        tasks = tasks.filter(completed=True)
    all_tasks = Task.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {
        'tasks': tasks, 'query': query, 'status': status,
        'total_count': all_tasks.count(),
        'pending_count': all_tasks.filter(completed=False).count(),
        'completed_count': all_tasks.filter(completed=True).count(),
    })

@login_required
def add_task(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, 'Task created successfully.')
        return redirect('dashboard')
    return render(request, 'task_form.html', {'form': form, 'page_title': 'Add a task'})

@login_required
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Task updated successfully.')
        return redirect('dashboard')
    return render(request, 'task_form.html', {'form': form, 'page_title': 'Edit task'})

@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
    return redirect('dashboard')

@login_required
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save(update_fields=['completed'])
    return redirect('dashboard')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'registration/register.html', {'form': form})
