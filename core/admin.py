from django.contrib import admin
from .models import Profile, Post, Like, Comment, Follow, Message, Story, StoryView

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'followers_count', 'following_count')
    search_fields = ('user__username', 'bio')
    list_filter = ('created_at',)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'caption', 'created_at', 'likes_count', 'comments_count')
    search_fields = ('user__username', 'caption')
    list_filter = ('created_at',)
    date_hierarchy = 'created_at'

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')
    search_fields = ('user__username', 'post__caption')
    list_filter = ('created_at',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'text', 'created_at')
    search_fields = ('user__username', 'text')
    list_filter = ('created_at',)
    date_hierarchy = 'created_at'

@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ('follower', 'following', 'created_at')
    search_fields = ('follower__username', 'following__username')
    list_filter = ('created_at',)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'message', 'is_read', 'created_at')
    search_fields = ('sender__username', 'receiver__username', 'message')
    list_filter = ('is_read', 'created_at')
    date_hierarchy = 'created_at'

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'caption', 'created_at', 'expires_at', 'is_expired')
    search_fields = ('user__username', 'caption')
    list_filter = ('created_at', 'expires_at')
    date_hierarchy = 'created_at'

@admin.register(StoryView)
class StoryViewAdmin(admin.ModelAdmin):
    list_display = ('story', 'user', 'viewed_at')
    search_fields = ('story__user__username', 'user__username')
    list_filter = ('viewed_at',)
    date_hierarchy = 'viewed_at'


