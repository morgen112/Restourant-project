from django.contrib import admin
from .models import Users
# Register your models here.

@admin.register(Users)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'email', 'is_staff']
    search_fields = ['username', 'email']
    list_filter = ['is_staff']

    def username(self, obj):
        return str(obj.username)