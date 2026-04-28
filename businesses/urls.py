from django.urls import path
from . import views

urlpatterns = [
    path('browse/', views.browse_businesses_view, name='browse_businesses'),
    path('send-pitch/<str:business_username>/',views.send_pitch_view,name='send_pitch'),
    path('handle-pitch/<str:pitch_id>/',views.handle_pitch_view,name='handle_pitch'),
]