from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'position', 'institution', 'created_at')
    search_fields = ('user__username', 'user__email', 'position', 'institution')
    list_filter = ('created_at',)
    date_hierarchy = 'created_at'
