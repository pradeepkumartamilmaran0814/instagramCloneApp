# Quick Start Guide

Get your Instagram clone running in 5 minutes!

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Setup Database

```bash
python manage.py migrate
```

## 3. Create Test Users

```bash
python create_test_users.py
```

This creates 5 test accounts:
- admin / admin123
- john_doe / test123
- jane_smith / test123
- mike_wilson / test123
- sarah_jones / test123

## 4. Start Server

```bash
daphne -b 0.0.0.0 -p 8000 instagramClone.asgi:application
```

## 5. Open Browser

Go to: http://127.0.0.1:8000/

## Quick Test

1. **Login**: Use admin / admin123
2. **Search**: Click 🔍 and type "john"
3. **Follow**: Visit john_doe's profile and click Follow
4. **Upload**: Click + icon to upload a post
5. **Story**: Click "Your Story" to upload a story
6. **Message**: Visit a profile and click Message

## Common Commands

### Start Server
```bash
daphne -b 0.0.0.0 -p 8000 instagramClone.asgi:application
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Access Admin Panel
http://127.0.0.1:8000/admin/

## Features to Try

✅ Upload posts with images
✅ Like and comment on posts
✅ Follow/unfollow users
✅ Upload 24-hour stories
✅ Send real-time messages
✅ Search for users
✅ Edit your profile
✅ View suggested users

## Important URLs

- **Home/Feed**: http://127.0.0.1:8000/
- **Login**: http://127.0.0.1:8000/login/
- **Signup**: http://127.0.0.1:8000/signup/
- **Upload Post**: http://127.0.0.1:8000/upload/
- **Upload Story**: http://127.0.0.1:8000/upload-story/
- **Search**: http://127.0.0.1:8000/search/
- **Messages**: http://127.0.0.1:8000/messages/
- **Admin**: http://127.0.0.1:8000/admin/

## Tips

💡 Use different browsers or incognito windows to test with multiple accounts
💡 Stories expire after 24 hours automatically
💡 Real-time chat requires WebSocket (Daphne server)
💡 Use search to find users quickly
💡 Follow users to see their posts in your feed

---

**That's it! You're ready to go!** 🚀
