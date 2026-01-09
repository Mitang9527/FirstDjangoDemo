from django.shortcuts import render, get_object_or_404
from .models import TestTask, TestReport
# Create your views here.

from django.contrib.auth.decorators import login_required

@login_required
def task_list(request):
    tasks = TestTask.objects.filter(assigned_to=request.user)
    return render(request, 'task_list.html', {'tasks': tasks})

def task_detail(request, task_id):
    task = get_object_or_404(TestTask, id=task_id)
    reports = TestReport.objects.filter(task=task)
    return render(request, 'task_detail.html', {'task': task, 'reports': reports})
