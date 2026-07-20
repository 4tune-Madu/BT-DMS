from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts', include('accounts.urls')),
    path('', include('core.urls')),
    path('dashboards/', include('dashboards.urls')),
    path('profile/', include('user_profile.urls')),
    path('staff/', include('staff.urls')),
    path('tickets/', include('ticketing.urls')),
    path('notifications/', include('notifications.urls')),
]