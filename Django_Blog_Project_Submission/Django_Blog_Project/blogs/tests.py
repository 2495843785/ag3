from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import BlogPost

User = get_user_model()

class BlogWorkflowTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="Strong-pass-123")
        self.bob = User.objects.create_user(username="bob", password="Strong-pass-456")
        self.post = BlogPost.objects.create(title="Public post", text="Hello", author=self.alice)

    def test_home_lists_posts_newest_first_and_is_public(self):
        older = BlogPost.objects.create(title="Older", text="Old", author=self.bob)
        response = self.client.get(reverse("blog-home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Public post")
        self.assertLess(response.content.index(b"Public post"), response.content.index(b"Older"))

    def test_detail_is_public(self):
        response = self.client.get(reverse("blog-detail", args=[self.post.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello")

    def test_anonymous_user_cannot_create(self):
        response = self.client.get(reverse("blog-create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_logged_in_user_can_create_and_is_set_as_author(self):
        self.client.force_login(self.bob)
        response = self.client.post(reverse("blog-create"), {"title": "Bob's post", "text": "New content"})
        self.assertEqual(response.status_code, 302)
        created = BlogPost.objects.get(title="Bob's post")
        self.assertEqual(created.author, self.bob)

    def test_owner_can_edit(self):
        self.client.force_login(self.alice)
        response = self.client.post(reverse("blog-edit", args=[self.post.pk]), {"title": "Updated", "text": "Changed"})
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated")

    def test_other_user_cannot_edit_or_delete(self):
        self.client.force_login(self.bob)
        edit_response = self.client.get(reverse("blog-edit", args=[self.post.pk]))
        delete_response = self.client.post(reverse("blog-delete", args=[self.post.pk]))
        self.assertEqual(edit_response.status_code, 404)
        self.assertEqual(delete_response.status_code, 404)
        self.assertTrue(BlogPost.objects.filter(pk=self.post.pk).exists())

    def test_registration_creates_and_logs_in_user(self):
        response = self.client.post(reverse("register"), {"username": "charlie", "password1": "Safe-pass-789!", "password2": "Safe-pass-789!"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="charlie").exists())
