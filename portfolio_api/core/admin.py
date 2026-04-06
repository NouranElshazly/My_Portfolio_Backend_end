from django.contrib import admin
from .models import AboutProfile


@admin.register(AboutProfile)
class AboutProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'email', 'is_available', 'updated_at')
