from django.db import models

# Create your models here.

class Comment(models.Model):
    task_id = models.ForeignKey('tasks.Task', on_delete=models.CASCADE, related_name='comments')
    author_id = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.task_id
