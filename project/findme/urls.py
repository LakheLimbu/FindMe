from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from jobs import views as jobs_views
from project.views import homepage
from jobs import api as jobs_api
from jobs import drf_views as jobs_drf_views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('oauth/', include('social_django.urls', namespace='social')),
    path('', homepage, name='homepage'),
    # DRF-protected API endpoints
    path('api/profile/<int:pk>/', jobs_drf_views.ProfileDetailView.as_view(), name='api_profile'),
    path('api/github/repos/<str:username>/', jobs_drf_views.GitHubReposAPIView.as_view(), name='api_github_repos'),
    path('api/github/webhook/', jobs_api.github_webhook, name='api_github_webhook'),
    # Browsable API login (session) and token obtain
    path('api-auth/', include('rest_framework.urls')),
    path('api/token-auth/', obtain_auth_token, name='api_token_auth'),
    path('jobs/', include('jobs.urls', namespace='jobs')),
    path('applications/', jobs_views.applications_list, name='applications'),
    path('', include('users.urls')),
    path('assessments/', include('assessments.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
