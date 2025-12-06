from django.shortcuts import render
from rest_framework import viewsets
from .serializers import TodoSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from .models import Todo

# Create your views here.

class TodoView(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    queryset = Todo.objects.all()

    @action(detail=False, methods=['get'])
    def completed_todos(self, request):
        # Custom logic: retrieve only completed todos
        completed = Todo.objects.filter(completed=True)
        serializer = self.get_serializer(completed, many=True)
        print(completed.first().title)
        return Response(serializer.data)