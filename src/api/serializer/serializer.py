from rest_framework.serializers import ModelSerializer
from apps.user.models import Users
from apps.comments.models import Comment
from apps.tasks.models import Tasks
from apps.project.models import Project
from api.serializer.serializer import UsersSeralizer


class UsersSerializer(ModelSerializer):

    class Meta:
        model = Users
        fields = '__all__'

class CommentSerializer(ModelSerializer):

    class Meta:
        model = Comment
        fields = '__all__'

class ProjectSerializer(ModelSerializer):
    owner = UsersSeralizer(read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'owner', 'created_at', 'updated_at']

class TasksSerializer(ModelSerializer):

    class Meta:
        model = Tasks
        fields = '__all__'