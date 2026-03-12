from rest_framework import viewsets
from .models import User, Post, Comment
from .serializers import UserSerializer, PostSerializer, CommentSerializer
from rest_framework.decorators import action
from rest_framework.response import Response

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=['get'])
    def activity(self, request, pk=None):
        user = self.get_object()
        post_count = Post.objects.filter(author=user).count()
        comment_count = Comment.objects.filter(post__author=user).count()
        return Response({
            'username': user.username,
            'post_count': post_count,
            'comment_count': comment_count,
        })

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    @action(detail=False, methods=['get'])
    def lightweight(self, request):
        posts = Post.objects.values('id', 'author_id')
        return Response(posts)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        post = self.get_object()
        user_id = request.data.get('user_id')
        user = User.objects.get(id=user_id)
        post.likes.add(user)
        return Response({'status': 'liked', 'likes': post.likes.count()})

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        comment = self.get_object()
        user_id = request.data.get('user_id')
        user = User.objects.get(id=user_id)
        comment.likes.add(user)
        return Response({'status': 'liked', 'likes': comment.likes.count()})
