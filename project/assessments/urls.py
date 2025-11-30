from django.urls import path
from . import views

urlpatterns = [
    path('', views.assessment_list, name='assessment_list'),
    path('<int:pk>/take/', views.take_assessment, name='take_assessment'),
    path('result/<int:pk>/', views.assessment_result, name='assessment_result'),
]
