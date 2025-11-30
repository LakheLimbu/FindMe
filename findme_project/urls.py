"""
URL configuration for findme_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from project.views import homepage, admin_dashboard, admin_switch_account
from project.jobs.views import applications_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homepage, name='homepage'),
    path('admin-dashboard/', admin_dashboard, name='admin-dashboard'),
    path('admin-switch-account/<int:user_id>/', admin_switch_account, name='admin-switch-account'),
    path('jobs/', include('project.jobs.urls', namespace='jobs')),
    path('applications/', applications_list, name='applications'),
    # path('oauth/', include('social_django.urls', namespace='social')),  # Requires social_django package
    path('', include('project.users.urls')),
]
