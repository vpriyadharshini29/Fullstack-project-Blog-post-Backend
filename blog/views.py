from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework import permissions


# PostViewSet provides list, retrieve, create, update, destroy
class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        # set the author to the logged-in user
        serializer.save(author=self.request.user)

# Simple endpoint to create a comment (POST) for a post
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_comment(request, post_id):
    # Beginners: we accept {"body": "Nice post!"} and attach current user & post
    try:
        post = Post.objects.get(id=post_id)
    except Post.DoesNotExist:
        return Response({'detail':'Post not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = CommentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(author=request.user, post=post)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Simple registration endpoint to create a user and return an auth token
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register(request):
    # Expecting: {"username":"alice","password":"pass123"}
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({'detail':'username and password required'}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
        return Response({'detail':'username already taken'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'user': {'id':user.id, 'username':user.username}})
