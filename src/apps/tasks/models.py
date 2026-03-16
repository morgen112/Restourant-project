from django.db import models

# Create your models here.

class Tasks(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    project_id = models.ForeignKey('projects.Projects', on_delete=models.CASCADE)
    assigned_to = models.ForeignKey('users.Users', on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title