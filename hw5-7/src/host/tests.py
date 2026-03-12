import base64
from django.test import TestCase
from django.contrib.auth.models import User as AuthUser
from .models import User, Post, Comment


class UserTests(TestCase):
    def setUp(self):
        self.auth_user = AuthUser.objects.create_user(username='admin', password='admin')
        self.user = User.objects.create(username='testuser')
        credentials = base64.b64encode(b'admin:admin').decode('utf-8')
        self.auth_header = f'Basic {credentials}'

    def test_get_users(self):
        response = self.client.get('/api/v1/users/')
        self.assertEqual(response.status_code, 200)

    def test_create_user_unauthorized(self):
        response = self.client.post('/api/v1/users/', {'username': 'newuser'}, content_type='application/json')
        self.assertEqual(response.status_code, 401)

    def test_create_user_authorized(self):
        response = self.client.post('/api/v1/users/', {'username': 'newuser'}, content_type='application/json', HTTP_AUTHORIZATION=self.auth_header)
        self.assertEqual(response.status_code, 201)

    def test_user_activity(self):
        response = self.client.get(f'/api/v1/users/{self.user.id}/activity/')
        self.assertEqual(response.status_code, 200)


class PostTests(TestCase):
    def setUp(self):
        self.auth_user = AuthUser.objects.create_user(username='admin', password='admin')
        self.user = User.objects.create(username='testuser')
        self.post = Post.objects.create(text='test post', author=self.user)
        credentials = base64.b64encode(b'admin:admin').decode('utf-8')
        self.auth_header = f'Basic {credentials}'

    def test_get_posts(self):
        response = self.client.get('/api/v1/posts/')
        self.assertEqual(response.status_code, 200)

    def test_create_post_unauthorized(self):
        response = self.client.post('/api/v1/posts/', {'text': 'hello', 'author': self.user.id}, content_type='application/json')
        self.assertEqual(response.status_code, 401)

    def test_create_post_authorized(self):
        response = self.client.post('/api/v1/posts/', {'text': 'hello', 'author': self.user.id}, content_type='application/json', HTTP_AUTHORIZATION=self.auth_header)
        self.assertEqual(response.status_code, 201)

    def test_post_lightweight(self):
        response = self.client.get('/api/v1/posts/lightweight/')
        self.assertEqual(response.status_code, 200)

    def test_like_post(self):
        response = self.client.post(f'/api/v1/posts/{self.post.id}/like/', {'user_id': self.user.id}, content_type='application/json', HTTP_AUTHORIZATION=self.auth_header)
        self.assertEqual(response.status_code, 200)


class CommentTests(TestCase):
    def setUp(self):
        self.auth_user = AuthUser.objects.create_user(username='admin', password='admin')
        self.user = User.objects.create(username='testuser')
        self.post = Post.objects.create(text='test post', author=self.user)
        self.comment = Comment.objects.create(text='test comment', post=self.post)
        credentials = base64.b64encode(b'admin:admin').decode('utf-8')
        self.auth_header = f'Basic {credentials}'

    def test_get_comments(self):
        response = self.client.get('/api/v1/comments/')
        self.assertEqual(response.status_code, 200)

    def test_like_comment(self):
        response = self.client.post(f'/api/v1/comments/{self.comment.id}/like/', {'user_id': self.user.id}, content_type='application/json', HTTP_AUTHORIZATION=self.auth_header)
        self.assertEqual(response.status_code, 200)

    def test_create_comment_authorized(self):
        response = self.client.post('/api/v1/comments/', {'text': 'new comment', 'post': self.post.id}, content_type='application/json', HTTP_AUTHORIZATION=self.auth_header)
        self.assertEqual(response.status_code, 201)

    def test_create_comment_unauthorized(self):
        response = self.client.post('/api/v1/comments/', {'text': 'new comment', 'post': self.post.id}, content_type='application/json')
        self.assertEqual(response.status_code, 401)

