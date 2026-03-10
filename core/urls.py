from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed, name='feed'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('upload/', views.upload_post, name='upload_post'),
    path('upload-story/', views.upload_story, name='upload_story'),
    path('story/<int:story_id>/', views.view_story, name='view_story'),
    path('story/<int:story_id>/delete/', views.delete_story, name='delete_story'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('get-comments/<int:post_id>/', views.get_comments, name='get_comments'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('follow/<str:username>/', views.follow_user, name='follow_user'),
    path('messages/', views.messages_list, name='messages_list'),
    path('messages/<str:username>/', views.chat_view, name='chat'),
    path('search/', views.search_user, name='search_user'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('profile/<str:username>/followers/', views.get_followers, name='get_followers'),
    path('profile/<str:username>/following/', views.get_following, name='get_following'),

]