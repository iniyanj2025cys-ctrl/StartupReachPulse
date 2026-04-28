from django.urls import path
from . import views

urlpatterns = [
    # Startup
    path('', views.startup_dashboard_view, name='dashboard'),
    path('pitches/', views.all_pitches_view, name='all_pitches'),
    path('meetings/', views.all_meetings_startup_view, name='all_meetings_startup'),
    path('feedback/', views.all_feedback_startup_view, name='all_feedback_startup'),

    # Business
    path('business/', views.business_dashboard_view, name='business_dashboard'),
    path('business/requests/', views.all_requests_view, name='all_requests'),
    path('business/meetings/', views.all_meetings_business_view, name='all_meetings_business'),
    path('business/feedback/', views.all_feedback_business_view, name='all_feedback_business'),
]