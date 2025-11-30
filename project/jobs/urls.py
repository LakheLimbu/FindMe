from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('employer/<str:username>/repos/', views.employer_repos, name='employer_repos'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('create/', views.job_create, name='job_create'),
    path('<int:pk>/edit/', views.job_edit, name='job_edit'),
    path('<int:pk>/delete/', views.job_delete, name='job_delete'),
    # Admin actions (staff only)
    path('admin/<int:pk>/approve/', views.admin_approve_job, name='admin_approve_job'),
    path('admin/<int:pk>/reject/', views.admin_reject_job, name='admin_reject_job'),
]
