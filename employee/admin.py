from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'age', 'department')
    search_fields = ('name', 'email', 'department')
    list_filter = ('department',)
