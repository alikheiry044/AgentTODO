
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Todo
from .forms import TodoForm


def render_task_page(request, todos, page_heading):
    return render(
        request,
        'todos/todo_form.html',
        {
            'todos': todos,
            'form': TodoForm(),
            'page_heading': page_heading,
            'total_count': Todo.objects.count(),
            'completed_count': Todo.objects.filter(
                completed=True
            ).count(),
            'pending_count': Todo.objects.filter(
                completed=False
            ).count(),
        }
    )


def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('todo_create')
    else:
        form = TodoForm()

    todos = Todo.objects.all().order_by('-created_at')

    return render(
        request,
        'todos/todo_form.html',
        {
            'form': form,
            'todos': todos,
            'page_heading': 'All Tasks',
            'total_count': Todo.objects.count(),
            'completed_count': Todo.objects.filter(completed=True).count(),
            'pending_count': Todo.objects.filter(completed=False).count(),
        }
    )


def todo_completed(request):
    todos = Todo.objects.filter(
        completed=True
    ).order_by('-created_at')

    return render_task_page(request, todos, 'Completed Tasks')


def todo_pending(request):
    todos = Todo.objects.filter(
        completed=False
    ).order_by('-created_at')

    return render_task_page(request, todos, 'Pending Tasks')


def todo_edit(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()
            return redirect('todo_create')
    else:
        form = TodoForm(instance=todo)

    return render(
        request,
        'todos/todo_edit.html',
        {'form': form, 'todo': todo}
    )


def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        todo.delete()
        return redirect('todo_create')

    return render(
        request,
        'todos/todo_confirm_delete.html',
        {'todo': todo}
    )


@require_POST
def todo_toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    todo.completed = not todo.completed
    todo.save()

    return redirect('todo_create')
