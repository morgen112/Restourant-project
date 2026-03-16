from django.db import models

# Create your models

class Project(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    owner_id = models.ForeignKey('auth.User', on_delete=models.CASCADE) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name