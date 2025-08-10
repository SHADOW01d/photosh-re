from django.urls import path
from . import views
from django.contrib.auth import views as auth_views  # For login/logout

urlpatterns = [
 
    path('', views.home, name='home'),
    
    
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='gallery/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
  
    path('welcome/', views.welcome, name='welcome'),
    path('photos/', views.photo_list, name='photo_list'),
    path('upload/', views.upload_photo, name='upload_photo'),
    path('like/<int:photo_id>/', views.like_photo, name='like_photo'),
]