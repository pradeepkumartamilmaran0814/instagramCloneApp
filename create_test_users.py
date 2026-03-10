import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'instagramClone.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Profile
from PIL import Image, ImageDraw, ImageFont
import io
from django.core.files.uploadedfile import InMemoryUploadedFile

def create_avatar(username, color):
    """Create a colorful avatar with user initials"""
    size = (200, 200)
    image = Image.new('RGB', size, color)
    draw = ImageDraw.Draw(image)
    
    # Get initials
    parts = username.split('_')
    if len(parts) >= 2:
        initials = (parts[0][0] + parts[1][0]).upper()
    else:
        initials = username[:2].upper()
    
    # Try to use a font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", 80)
    except:
        font = ImageFont.load_default()
    
    # Get text size and center it
    bbox = draw.textbbox((0, 0), initials, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2 - 10)
    
    # Draw white text
    draw.text(position, initials, fill='white', font=font)
    
    # Save to memory
    output = io.BytesIO()
    image.save(output, format='JPEG', quality=95)
    output.seek(0)
    
    return InMemoryUploadedFile(
        output, 'ImageField', f"{username}_avatar.jpg",
        'image/jpeg', output.getbuffer().nbytes, None
    )

# Test users data with colors for avatars
test_users = [
    {'username': 'john_doe', 'email': 'john@example.com', 'password': 'test123', 'bio': 'Photography enthusiast 📸', 'color': (33, 150, 243)},  # Blue
    {'username': 'jane_smith', 'email': 'jane@example.com', 'password': 'test123', 'bio': 'Travel blogger ✈️', 'color': (233, 30, 99)},  # Pink
    {'username': 'mike_wilson', 'email': 'mike@example.com', 'password': 'test123', 'bio': 'Food lover 🍕', 'color': (76, 175, 80)},  # Green
    {'username': 'sarah_jones', 'email': 'sarah@example.com', 'password': 'test123', 'bio': 'Fitness coach 💪', 'color': (255, 152, 0)},  # Orange
    {'username': 'alex_brown', 'email': 'alex@example.com', 'password': 'test123', 'bio': 'Software developer 💻', 'color': (103, 58, 183)},  # Deep Purple
    {'username': 'emma_davis', 'email': 'emma@example.com', 'password': 'test123', 'bio': 'Fashion designer 👗', 'color': (244, 67, 54)},  # Red
    {'username': 'chris_martin', 'email': 'chris@example.com', 'password': 'test123', 'bio': 'Music producer 🎵', 'color': (0, 188, 212)},  # Cyan
    {'username': 'lisa_anderson', 'email': 'lisa@example.com', 'password': 'test123', 'bio': 'Yoga instructor 🧘', 'color': (139, 195, 74)},  # Light Green
    {'username': 'david_lee', 'email': 'david@example.com', 'password': 'test123', 'bio': 'Chef & food critic 🍳', 'color': (255, 87, 34)},  # Deep Orange
    {'username': 'sophia_taylor', 'email': 'sophia@example.com', 'password': 'test123', 'bio': 'Artist & painter 🎨', 'color': (156, 39, 176)},  # Purple
]

print('\n' + '='*70)
print('  CREATING 10 TEST USERS WITH PROFILE PICTURES')
print('='*70 + '\n')

created_count = 0
skipped_count = 0

for user_data in test_users:
    username = user_data['username']
    
    if not User.objects.filter(username=username).exists():
        # Create user
        user = User.objects.create_user(
            username=user_data['username'],
            email=user_data['email'],
            password=user_data['password']
        )
        
        # Update profile bio
        profile = user.profile
        profile.bio = user_data['bio']
        
        # Create and save avatar
        avatar = create_avatar(username, user_data['color'])
        profile.profile_picture.save(f"{username}_avatar.jpg", avatar, save=True)
        
        print(f"✅ Created: {username}")
        print(f"   Email: {user_data['email']}")
        print(f"   Password: {user_data['password']}")
        print(f"   Bio: {user_data['bio']}")
        print(f"   Avatar: Generated with color {user_data['color']}\n")
        
        created_count += 1
    else:
        print(f"⚠️  User '{username}' already exists - skipping\n")
        skipped_count += 1

print('='*70)
print(f'  ✅ Created: {created_count} users')
print(f'  ⚠️  Skipped: {skipped_count} users (already exist)')
print('='*70)

# Show all users
print('\n' + '='*70)
print('  ALL USERS IN DATABASE')
print('='*70 + '\n')

all_users = User.objects.all().order_by('username')
for i, user in enumerate(all_users, 1):
    has_pic = "✅" if user.profile.profile_picture else "❌"
    print(f"{i:2}. {has_pic} {user.username:20} | {user.email:25} | {user.profile.bio}")

print(f'\n  Total users: {all_users.count()}')
print('='*70)

print('\n💡 TIP: You can now login with any of these accounts!')
print('   Username: any username above')
print('   Password: test123 (or admin123 for admin)\n')
