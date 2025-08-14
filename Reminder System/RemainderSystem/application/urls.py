from django.contrib import admin
from django.urls import path
from application import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home, name='home'),
    path('automated_reminders/',views.automated_reminders, name='automated_reminders'),
    path('personalized_notifications/',views.personalized_notifications, name='personalized_notifications'),
    path('problem_statement/',views.problem_statement, name='problem_statement'),
    path('recurring_events/',views.recurring_events, name='recurring_events'),
    path('task_management/',views.task_management, name='task_management'),
    path('login_form/',views.login_form, name='login_form'),
    path('registration_form/',views.registration_form, name='registration_form'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.index, name='index'),  # Homepage (index.html)
    path('view_tasks/', views.view_tasks, name='view_tasks'),  # Table view
    path('complete-task/<int:task_id>/', views.complete_task, name='complete_task'),
    path('edit-task/<int:task_id>/', views.edit_task, name='edit_task'),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('s_events/', views.s_events, name='s_events'),
    
]
