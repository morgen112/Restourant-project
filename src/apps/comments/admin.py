from django.contrib import admin
from .models import Comment

# Register your models here.

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'content_object', 'text', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('text', 'user__username')

    def content_object(self, obj):
        return str(obj.content_object)