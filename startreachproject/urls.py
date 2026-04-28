from django.contrib import admin
from django.urls import path, include
from accounts import views as account_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', account_views.landing_view, name='landing'),
    path('role/', account_views.choose_role_view, name='choose_role'),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('businesses/', include('businesses.urls')),
    path('feedback/', include('feedback.urls')),
]