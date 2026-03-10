# Instagram Clone

A full-featured Instagram clone built with Django, featuring real-time messaging, stories, and a modern UI.

## Features

- 🔐 User authentication (signup, login, logout)
- 👤 User profiles with avatars and bios
- 📸 Upload and share photos with captions
- ❤️ Like and comment on posts
- 👥 Follow/unfollow users
- 💬 Real-time messaging with WebSockets
- 📱 Instagram Stories (24-hour expiration)
- 🔍 Search users
- 🎨 Instagram-inspired UI
- 📊 Suggested users sidebar

## Tech Stack

- **Backend:** Django 6.0
- **Frontend:** HTML, CSS, JavaScript, jQuery
- **Real-time:** Django Channels, WebSockets
- **Database:** SQLite
- **ASGI Server:** Daphne

## Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd instagramClone
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Create test users (optional):
```bash
python create_test_users.py
```

5. Start the server:
```bash
daphne -b 0.0.0.0 -p 8000 instagramClone.asgi:application
```

6. Open your browser:
```
http://127.0.0.1:8000/
```

## Test Accounts

After running `create_test_users.py`, you'll have these accounts:

| Username | Password | Bio |
|----------|----------|-----|
| admin | admin123 | developer |
| john_doe | test123 | Photography enthusiast 📸 |
| jane_smith | test123 | Travel blogger ✈️ |
| mike_wilson | test123 | Food lover 🍕 |
| sarah_jones | test123 | Fitness coach 💪 |

## Usage

### Basic Features

1. **Sign Up / Login**
   - Create a new account or login with test accounts
   - Access: http://127.0.0.1:8000/login/

2. **Upload Posts**
   - Click the upload icon in navbar
   - Select an image and add a caption
   - Access: http://127.0.0.1:8000/upload/

3. **Upload Stories**
   - Click "Your Story" at the top of feed
   - Stories expire after 24 hours
   - Access: http://127.0.0.1:8000/upload-story/

4. **Search Users**
   - Click search icon in navbar
   - Type username to find users
   - Access: http://127.0.0.1:8000/search/

5. **Send Messages**
   - Visit a user's profile
   - Click "Message" button
   - Real-time chat with WebSocket
   - Access: http://127.0.0.1:8000/messages/

6. **Follow Users**
   - Visit any user's profile
   - Click "Follow" button
   - See their posts in your feed

## Project Structure

```
instagramClone/
├── core/                      # Main app
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── urls.py               # URL routing
│   ├── consumers.py          # WebSocket consumers
│   ├── templates/            # HTML templates
│   └── migrations/           # Database migrations
├── instagramClone/           # Project settings
│   ├── settings.py           # Django settings
│   ├── urls.py               # Root URL config
│   ├── asgi.py               # ASGI config
│   └── wsgi.py               # WSGI config
├── static/                   # Static files
│   └── css/
│       └── instagram.css     # Main stylesheet
├── media/                    # User uploads
│   ├── posts/                # Post images
│   ├── profiles/             # Profile pictures
│   └── stories/              # Story images
├── manage.py                 # Django management
├── requirements.txt          # Python dependencies
├── create_test_users.py      # Create test accounts
├── TEST_ACCOUNTS.txt         # Test account info
└── README.md                 # This file
```

## Models

### User Profile
- Profile picture
- Bio
- Followers/Following count

### Post
- Image
- Caption
- Likes
- Comments
- Timestamp

### Story
- Image
- Caption
- Expires after 24 hours
- View tracking

### Message
- Real-time chat
- WebSocket support
- Read status

### Follow
- Follow/unfollow system
- Follower count

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Feed page |
| `/login/` | GET/POST | Login page |
| `/signup/` | GET/POST | Signup page |
| `/logout/` | GET | Logout |
| `/profile/<username>/` | GET | User profile |
| `/edit-profile/` | GET/POST | Edit profile |
| `/upload/` | GET/POST | Upload post |
| `/upload-story/` | GET/POST | Upload story |
| `/story/<id>/` | GET | View story |
| `/search/` | GET | Search users |
| `/messages/` | GET | Messages list |
| `/messages/<username>/` | GET | Chat with user |
| `/like/<post_id>/` | GET | Like/unlike post |
| `/comment/<post_id>/` | POST | Add comment |
| `/follow/<username>/` | GET | Follow/unfollow user |

## WebSocket

Real-time messaging uses WebSocket:

```
ws://127.0.0.1:8000/ws/chat/<username>/
```

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

### Admin Panel
Access at: http://127.0.0.1:8000/admin/

### Making Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## Important Notes

1. **Always use Daphne** for WebSocket support:
   ```bash
   daphne -b 0.0.0.0 -p 8000 instagramClone.asgi:application
   ```

2. **Don't use `runserver`** - it doesn't support WebSockets

3. **Media files** are stored in `media/` directory

4. **Static files** are in `static/` directory

## Troubleshooting

### WebSocket not working
- Make sure you're using Daphne, not runserver
- Check that channels and channels-redis are installed

### Images not showing
- Check MEDIA_URL and MEDIA_ROOT in settings.py
- Ensure media files exist in media/ directory

### Users not appearing
- Use the search feature to find users
- Check that users exist in database
- Clear browser cache (Ctrl+F5)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is for educational purposes.

## Credits

Built with Django and inspired by Instagram's design and features.

---

**Enjoy your Instagram clone!** 🎉
