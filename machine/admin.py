from django.contrib import admin
from .models import machine

# Register your models here.
@admin.register(machine)
class machineadmin(admin.ModelAdmin):
    list_display = ('machine_name', 'type', 'status')
    search_fields = ('machine_name', 'type',)
    list_filter = ('status','type')