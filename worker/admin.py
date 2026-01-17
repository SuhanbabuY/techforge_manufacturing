from django.contrib import admin
from .models import worker

@admin.register(worker)
class workeradmin(admin.ModelAdmin):
    list_display = ('worker_name', 'role', 'shift')
    search_fields = ('worker_name', 'role',)
    list_filter = ('role', 'shift',)

# Register your models here.
