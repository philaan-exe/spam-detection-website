from django.contrib import admin
from django.urls import path
from spam_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('analyze/', views.analyze_message, name='analyze_message'),
]
