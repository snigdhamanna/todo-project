from django.shortcuts import render
from .forms import TaskForm


#added
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

# todoapp/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

@login_required
def task_list(request):
    #tasks = Task.objects.all()
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'task_list.html', {'tasks': tasks})

@login_required
def task_detail(request, id):
    #task = get_object_or_404(Task, id=id)
    task = get_object_or_404(Task, id=id, user=request.user)
    return render(request, 'task_detail.html', {'task': task})

@login_required

# def task_add(request):
#     if request.method == 'POST':
#         title = request.POST.get('title')
#         #Task.objects.create(title=title)
#         Task.objects.create(title=title, user=request.user)  # <-- associate task with the logged-in user 
#         return redirect('task_list')
#     return render(request, 'task_add.html')

def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'task_add.html',{'form': form})



#@login_required
# def task_edit(request, id):
#     #task = get_object_or_404(Task, id=id)
#     task = get_object_or_404(Task, id=id, user=request.user)
#     if request.method == 'POST':
#         task.title = request.POST.get('title')
#         task.done = request.POST.get('done') == 'on'
#         task.save()
#         return redirect('task_list')
#     return render(request, 'task_edit.html', {'task': task})


@login_required
def task_edit(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)   # ownership check, already fixed earlier
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)   # bind submitted data AND the existing object
        if form.is_valid():
            form.save()   # updates the existing task, no need for commit=False here
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)   # pre-fill the form with the task's current values
    return render(request, 'task_edit.html', {'form': form})

@login_required
def task_delete(request, id):

    #task = get_object_or_404(Task, id=id)
    task = get_object_or_404(Task, id=id, user=request.user)
    task.delete()
    return redirect('task_list')

# Learning Git
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # Redirect to the login page after successful signup
        
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})