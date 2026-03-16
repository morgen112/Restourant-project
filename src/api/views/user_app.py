from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny
from apps.user.models import Users
from apps.comments.models import Comment
from apps.tasks.models import Tasks
from apps.project.models import Project
from api.serializer.serializer import UsersSeralizer, ProjectSerializer, TasksSerializer, CommentSerializer
from api.pagination import MyCustomPaginator


class UsersModeViewSet(ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UsersSeralizer
    permission_classes = [AllowAny]
    pagination_class = MyCustomPaginator

class CommentModeViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [AllowAny]
    pagination_class = MyCustomPaginator

class ProjectModeViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [AllowAny]
    pagination_class = MyCustomPaginator


class TasksModeViewSet(ModelViewSet):
    queryset = Tasks.objects.all()
    serializer_class = TasksSerializer
    permission_classes = [AllowAny]
    pagination_class = MyCustomPaginator