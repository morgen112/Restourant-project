from django.contrib import admin
from .models import Project

# Register your models here.

@admin.register(Project)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'content', 'created_at')
    search_fields = ('author', 'content')
    list_filter = ('created_at',)

    def content(self, obj):
        return str(obj.content)