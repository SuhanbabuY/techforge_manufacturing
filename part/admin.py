from django.contrib import admin
from .models import part

# Register your models here.
@admin.register(part)
class partadmin(admin.ModelAdmin):
    list_display = ('part_name', 'material', 'unit_cost', 'stock_quantity')
    search_fields = ('part_name','material',)
    list_filter = ('material',)
