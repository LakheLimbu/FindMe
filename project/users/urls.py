from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/unlink/<str:provider>/', views.unlink_social, name='unlink_social'),
    path('profile/step/<str:step>/', views.profile_step, name='profile_step'),
    path('api/municipalities/', views.municipality_list, name='api_municipalities'),
    
    # Email verification
    path('verify-email/<token>/', views.verify_email, name='verify_email'),
    path('resend-verification/', views.resend_verification_email, name='resend_verification'),
    
    # Password reset
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('reset/<uidb64>/<token>/', views.password_reset_confirm, name='password_reset_confirm'),
    
    # Profile completion
    path('profile-completion/', views.profile_completion, name='profile_completion'),
    
    # Account settings
    path('settings/', views.settings_view, name='settings'),
    path('settings/delete/', views.delete_account, name='delete_account'),
    
    # Candidate profile setup steps
    path('setup/personal/', views.personal_step, name='personal'),
    path('setup/experience/', views.experience_step, name='experience'),
    path('setup/education/', views.education_step, name='education'),
    path('setup/additional/', views.additional_step, name='additional'),
    # Switch account mode (toggle between candidate/employer)
    path('switch-account/', views.switch_account_mode, name='switch_account'),
]
