from django.urls import path
from . import views

urlpatterns = [
    path('give-feedback/<str:meeting_id>/', views.give_feedback_view, name='give_feedback'),
]