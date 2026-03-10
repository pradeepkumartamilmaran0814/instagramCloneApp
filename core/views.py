from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.db.models import Q
from .models import Profile, Post, Like, Comment, Follow, Message
from django.contrib import messages
from django import forms

class SignUpForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        self.fields['password1'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
        self.fields['password2'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('feed')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('feed')
    else:
        form = SignUpForm()
    
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('feed')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('feed')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def feed(request):
    from .models import Story
    from django.utils import timezone
    
    following_users = Follow.objects.filter(follower=request.user).values_list('following', flat=True)
    posts = Post.objects.filter(Q(user__in=following_users) | Q(user=request.user)).order_by('-created_at')
    
    if not posts.exists():
        posts = Post.objects.all().order_by('-created_at')[:20]
    
    suggested_users = User.objects.exclude(id=request.user.id).exclude(
        id__in=following_users
    )[:5]
    
    for post in posts:
        post.user_has_liked = Like.objects.filter(user=request.user, post=post).exists()
        post.comments_list = post.comments.all()[:3]
    
    # Get active stories from **any** user so that everyone can see posted stories
    stories_users = User.objects.filter(
        stories__expires_at__gt=timezone.now()
    ).distinct()
    
    # Get user's own active story (could be None) and a simple flag
    user_story = Story.objects.filter(
        user=request.user,
        expires_at__gt=timezone.now()
    ).order_by('created_at').first()
    user_has_story = user_story is not None
    
    return render(request, 'feed.html', {
        'posts': posts,
        'suggested_users': suggested_users,
        'stories_users': stories_users,
        'user_has_story': user_has_story,
        'user_story': user_story
    })

@login_required
def upload_post(request):
    if request.method == "POST":
        file = request.FILES.get('file')
        caption = request.POST.get('caption', '')

        if file:
            # Create a Post
            Post.objects.create(
                user=request.user,
                image=file,
                caption=caption
            )
            messages.success(request, 'Post uploaded successfully!')
            return redirect('feed')
        else:
            messages.error(request, 'Please select a file')

    return render(request, 'upload_post.html')

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    return JsonResponse({
        'liked': liked,
        'likes_count': post.likes_count
    })

@login_required
def add_comment(request, post_id):
    if request.method == "POST":
        post = get_object_or_404(Post, id=post_id)
        text = request.POST.get('comment', '').strip()

        if text:
            comment = Comment.objects.create(
                user=request.user,
                post=post,
                text=text
            )

            return JsonResponse({
                'success': True,
                'username': request.user.username,
                'comment': text,
                'comment_id': comment.id
            })

    return JsonResponse({'success': False})

@login_required
def profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile
    posts = Post.objects.filter(user=user)
    posts_count = posts.count()
    


    followers = Follow.objects.filter(following=user).count()
    following = Follow.objects.filter(follower=user).count()
    
    is_following = False
    if request.user.is_authenticated and request.user != user:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=user
        ).exists()

    return render(request, 'profile.html', {
        'profile_user': user,
        'profile': profile,
        'posts': posts,
        'posts_count': posts_count,
        'followers': followers,
        'following': following,
        'is_following': is_following
    })

@login_required
def edit_profile(request):
    if request.method == 'POST':
        bio = request.POST.get('bio', '')
        profile_picture = request.FILES.get('profile_picture')
        
        profile = request.user.profile
        profile.bio = bio
        
        if profile_picture:
            profile.profile_picture = profile_picture
        
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile', username=request.user.username)
    
    return render(request, 'edit_profile.html', {'profile': request.user.profile})

@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)
    
    if user_to_follow == request.user:
        return JsonResponse({'error': 'Cannot follow yourself'}, status=400)
    
    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=user_to_follow
    )

    if not created:
        follow.delete()
        following = False
    else:
        following = True

    return JsonResponse({
        'following': following,
        'followers_count': Follow.objects.filter(following=user_to_follow).count()
    })

@login_required
def messages_list(request):
    sent = Message.objects.filter(sender=request.user).values_list('receiver', flat=True).distinct()
    received = Message.objects.filter(receiver=request.user).values_list('sender', flat=True).distinct()
    
    user_ids = set(list(sent) + list(received))
    conversations = User.objects.filter(id__in=user_ids)
    
    return render(request, 'messages_list.html', {'conversations': conversations})

@login_required
def chat_view(request, username):
    receiver = get_object_or_404(User, username=username)

    chats = Message.objects.filter(
        Q(sender=request.user, receiver=receiver) | 
        Q(sender=receiver, receiver=request.user)
    ).order_by('created_at')
    
    Message.objects.filter(sender=receiver, receiver=request.user, is_read=False).update(is_read=True)

    # Get all users the current user has chatted with
    sent_to = Message.objects.filter(sender=request.user).values_list('receiver', flat=True).distinct()
    received_from = Message.objects.filter(receiver=request.user).values_list('sender', flat=True).distinct()
    conversation_user_ids = set(sent_to) | set(received_from)
    
    # Get user objects and their last messages
    all_conversations = []
    for user_id in conversation_user_ids:
        user = User.objects.get(id=user_id)
        last_msg = Message.objects.filter(
            Q(sender=request.user, receiver=user) | 
            Q(sender=user, receiver=request.user)
        ).order_by('-created_at').first()
        
        user.last_message = last_msg.message if last_msg else None
        all_conversations.append(user)
    
    # Sort by most recent message
    all_conversations.sort(key=lambda x: Message.objects.filter(
        Q(sender=request.user, receiver=x) | 
        Q(sender=x, receiver=request.user)
    ).order_by('-created_at').first().created_at if Message.objects.filter(
        Q(sender=request.user, receiver=x) | 
        Q(sender=x, receiver=request.user)
    ).exists() else timezone.now(), reverse=True)

    if request.method == "POST":
        msg = request.POST.get('message', '').strip()

        if msg:
            Message.objects.create(
                sender=request.user,
                receiver=receiver,
                message=msg
            )
            return redirect('chat', username=username)

    return render(request, 'messages.html', {
        'chats': chats,
        'receiver': receiver,
        'all_conversations': all_conversations
    })

@login_required
def search_user(request):
    query = request.GET.get('q', '').strip()
    users = []
    
    if query:
        users = User.objects.filter(
            Q(username__icontains=query) | Q(first_name__icontains=query) | Q(last_name__icontains=query)
        ).exclude(id=request.user.id)[:20]

    return render(request, 'search.html', {
        'users': users,
        'query': query
    })

@login_required
def get_comments(request, post_id):
    """API endpoint to get comments for a post"""
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all()
    
    comments_data = []
    for comment in comments:
        comments_data.append({
            'username': comment.user.username,
            'text': comment.text,
            'avatar': comment.user.profile.profile_picture.url if comment.user.profile.profile_picture else '/media/profiles/default.jpg'
        })
    
    return JsonResponse({'comments': comments_data})

@login_required
def upload_story(request):
    """Upload a new story"""
    if request.method == 'POST':
        image = request.FILES.get('image')
        caption = request.POST.get('caption', '')
        
        if image:
            from .models import Story, StoryView
            # create story and record that the poster has 'viewed' it immediately
            story = Story.objects.create(
                user=request.user,
                image=image,
                caption=caption
            )
            StoryView.objects.get_or_create(story=story, user=request.user)

            messages.success(request, 'Story uploaded successfully!')
            # send the user straight to their new story so they can view it
            return redirect('view_story', story_id=story.id)
        else:
            messages.error(request, 'Please select an image')
    
    return render(request, 'upload_story.html')

@login_required
def view_story(request, story_id):
    """View a specific story"""
    from .models import Story, StoryView
    from django.utils import timezone
    
    story = get_object_or_404(Story, id=story_id)
    
    # Check if story is expired
    if story.is_expired:
        messages.error(request, 'This story has expired')
        return redirect('feed')
    
    # always record a view (unique_together prevents duplicates)
    StoryView.objects.get_or_create(story=story, user=request.user)
    
    # Get all stories from this user
    user_stories = Story.objects.filter(
        user=story.user,
        expires_at__gt=timezone.now()
    ).order_by('created_at')
    
    # Get current story index
    story_index = list(user_stories).index(story)
    
    # Get next and previous stories
    next_story = user_stories[story_index + 1] if story_index < len(user_stories) - 1 else None
    prev_story = user_stories[story_index - 1] if story_index > 0 else None
    
    return render(request, 'view_story.html', {
        'story': story,
        'next_story': next_story,
        'prev_story': prev_story,
        'views_count': story.views.count()
    })

@login_required
def delete_story(request, story_id):
    """Delete own story"""
    from .models import Story
    story = get_object_or_404(Story, id=story_id, user=request.user)
    story.delete()
    messages.success(request, 'Story deleted successfully!')
    return redirect('feed')


@login_required
def get_followers(request, username):
    """Get list of followers for a user"""
    user = get_object_or_404(User, username=username)
    followers = Follow.objects.filter(following=user).select_related('follower__profile')
    
    followers_list = []
    for follow in followers:
        follower = follow.follower
        is_following = Follow.objects.filter(
            follower=request.user,
            following=follower
        ).exists() if request.user != follower else False
        
        followers_list.append({
            'username': follower.username,
            'bio': follower.profile.bio,
            'avatar': follower.profile.profile_picture.url if follower.profile.profile_picture else '/media/profiles/default.jpg',
            'is_following': is_following,
            'is_self': request.user == follower
        })
    
    return JsonResponse({'followers': followers_list})


@login_required
def get_following(request, username):
    """Get list of users that this user is following"""
    user = get_object_or_404(User, username=username)
    following = Follow.objects.filter(follower=user).select_related('following__profile')
    
    following_list = []
    for follow in following:
        followed_user = follow.following
        is_following = Follow.objects.filter(
            follower=request.user,
            following=followed_user
        ).exists() if request.user != followed_user else False
        
        following_list.append({
            'username': followed_user.username,
            'bio': followed_user.profile.bio,
            'avatar': followed_user.profile.profile_picture.url if followed_user.profile.profile_picture else '/media/profiles/default.jpg',
            'is_following': is_following,
            'is_self': request.user == followed_user
        })
    
    return JsonResponse({'following': following_list})


# Reel-related views removed. The project no longer supports reels.
