from django.contrib import admin

from .models import TaskGroup, Task

class TaskInLine(admin.TabularInline):
    model = Task

class TaskGroupAdmin(admin.ModelAdmin):
    model = TaskGroup
    inlines = [TaskInLine,]


class TaskAdmin(admin.ModelAdmin):
    model = Task
    search_fields = ('name',)
    list_display = ('name', 'due_date',)
    list_filter = ('due_date',)

    fieldsets = [
        ('Details', {
            'fields': [
                ('name', 'taskgroup'), 'due_date',
                'task_image'
            ]
        })
    ]


admin.site.register(Task, TaskAdmin)
admin.site.register(TaskGroup, TaskGroupAdmin)
# Register your models here.
