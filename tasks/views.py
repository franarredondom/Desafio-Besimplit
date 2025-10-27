from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseBadRequest
from django.template.loader import render_to_string
from .models import Task
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import TaskSerializer
from django.db.models import Count, Q




class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by("-created_at")
    serializer_class = TaskSerializer

    @action(detail=True, methods=["post"])
    def toggle(self, request, pk=None):
        task = self.get_object()
        task.completed = not task.completed
        task.save(update_fields=["completed"])
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)


def index(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/index.html', {'tasks': tasks})

def task_row(request, pk):
    task = get_object_or_404(Task, pk=pk)
    html = render_to_string('tasks/partials/_task_row.html', {'task': task}, request=request)
    return HttpResponse(html)

def task_create(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid method')
    title = (request.POST.get('title') or '').strip()
    description = (request.POST.get('description') or '').strip()
    if not title:
        return HttpResponseBadRequest('El título es obligatorio')
    task = Task.objects.create(title=title, description=description)
    row_html = render_to_string('tasks/partials/_task_row.html', {'task': task}, request=request)
    return HttpResponse(row_html, status=201)

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'GET':
        html = render_to_string('tasks/partials/_task_form.html', {'task': task}, request=request)
        return HttpResponse(html)
    # POST -> guardar
    title = (request.POST.get('title') or '').strip()
    description = (request.POST.get('description') or '').strip()
    if not title:
        form_html = render_to_string('tasks/partials/_task_form.html', {'task': task}, request=request)
        return HttpResponse(form_html, status=400)
    task.title = title
    task.description = description
    task.save()
    row_html = render_to_string('tasks/partials/_task_row.html', {'task': task}, request=request)
    return HttpResponse(row_html)

def task_toggle(request, pk):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid method')
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    html = render_to_string('tasks/partials/_task_row.html', {'task': task}, request=request)
    return HttpResponse(html)

def task_delete(request, pk):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid method')
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return HttpResponse("")  # <- importante para htmx

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by("-created_at")
    serializer_class = TaskSerializer

    @action(detail=True, methods=["post"])
    def toggle(self, request, pk=None):
        task = self.get_object()
        task.completed = not task.completed
        task.save(update_fields=["completed"])
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

def dashboard(request):
    total = Task.objects.count()
    completadas = Task.objects.filter(completed=True).count()
    pendientes = total - completadas
    porcentaje = round((completadas / total) * 100, 1) if total > 0 else 0

    data = {
        'total': total,
        'completadas': completadas,
        'pendientes': pendientes,
        'porcentaje': porcentaje,
    }
    return render(request, 'tasks/dashboard.html', data)
