from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
   #path('', views.api_home, name='api_home'),
    path('', views.api_home, name='api_home'),
    path('auth/', obtain_auth_token),
    # Add more API endpoints here as needed
    # Example: path('another-endpoint/', views.another_view, name='another_view'),
] 