from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/',          admin.site.urls),
    path('',                include('accounts.urls')),
    path('passes/',         include('passes.urls')),
    path('students/',       include('students.urls')),
    path('gate/',           include('gate.urls')),
    path('notifications/',  include('notifications.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)