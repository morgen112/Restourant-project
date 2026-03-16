from django.contrib import admin
from .models import Tasks

# Register your models here.

@admin.register(Tasks)
class TasksAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'description', 'status', 'created_at', 'updated_at']
    list_filter = ['status', 'created_at']
    search_fields = ['title', 'description']

    def __str__(self):
        return self.title 