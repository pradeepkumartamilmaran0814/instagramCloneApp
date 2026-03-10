from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Story, StoryView


class StoryBehaviorTests(TestCase):
    def setUp(self):
        # create two users
        self.u1 = User.objects.create_user(username='alice', password='pass')
        self.u2 = User.objects.create_user(username='bob', password='pass')

    def test_story_is_visible_to_other_users(self):
        # alice posts a story
        self.client.login(username='alice', password='pass')
        image = self._get_dummy_image()
        response = self.client.post('/upload-story/', {'image': image})
        # should redirect to view page
        self.assertEqual(response.status_code, 302)
        story = Story.objects.first()
        self.assertIsNotNone(story)

        # bob should be able to see alice's story via the feed
        self.client.logout()
        self.client.login(username='bob', password='pass')
        resp2 = self.client.get('/')
        self.assertContains(resp2, 'alice')

    def test_owner_view_is_recorded(self):
        # alice posts story and should immediately have a view record
        self.client.login(username='alice', password='pass')
        image = self._get_dummy_image()
        self.client.post('/upload-story/', {'image': image})
        story = Story.objects.first()
        self.assertEqual(StoryView.objects.filter(story=story, user=self.u1).count(), 1)

    def _get_dummy_image(self):
        # create a small in-memory image file
        from io import BytesIO
        from django.core.files.uploadedfile import SimpleUploadedFile
        from PIL import Image

        buf = BytesIO()
        image = Image.new('RGB', (10, 10), color='white')
        image.save(buf, format='JPEG')
        buf.seek(0)
        return SimpleUploadedFile('test.jpg', buf.read(), content_type='image/jpeg')
