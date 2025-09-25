from rest_framework import viewsets, permissions
from .serializers import TaskSerializer
from tasks.models import Task

class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj): return obj.owner == request.user

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    def get_queryset(self): return Task.objects.filter(owner=self.request.user)
    def perform_create(self, serializer): serializer.save(owner=self.request.user)
