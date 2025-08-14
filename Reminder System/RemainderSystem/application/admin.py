from django.contrib import admin
from application.models import User_table, Task
from django.utils import timezone


# Register your models here
admin.site.register(User_table)

# application/admin.py
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'started_date', 'end_date', 'completed', 'days_remaining')
    list_filter = ('completed', 'started_date')
    search_fields = ('title', 'description')
    date_hierarchy = 'started_date'
    ordering = ('-started_date',)
    
    def days_remaining(self, obj):
        if obj.completed:
            return "Completed"
        delta = obj.end_date - timezone.now()
        if delta.days >= 0:
            return f"{delta.days} days remaining"
        return f"Overdue by {-delta.days} days"
    days_remaining.short_description = 'Status'
    days_remaining.admin_order_field = 'end_date'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)
    
    def save_model(self, request, obj, form, change):
        if not obj.user_id:
            obj.user = request.user
        super().save_model(request, obj, form, change)