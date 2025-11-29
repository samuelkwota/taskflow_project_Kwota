from django.contrib import admin
from django.urls import path, include
from tasks import views

urlpatterns=[
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('tasks/', include('tasks.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout
    path('accounts/register/', views.register, name='register'),
]
