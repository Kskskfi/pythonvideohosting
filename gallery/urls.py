from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('account/', views.account, name='account'),
    path('upload_video/', views.upload_video, name='upload_video'),
    path('like_video/<int:video_id>/', views.like_video, name='like_video'),
    path('add_comment/<int:video_id>/', views.add_comment, name='add_comment'),
    path('filter_videos/', views.filter_videos, name='filter_videos'),
]
