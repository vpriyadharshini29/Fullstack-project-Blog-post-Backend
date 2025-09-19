from rest_framework import serializers
from .models import Post, Comment
from django.contrib.auth.models import User

# Serializer converts model instances to JSON and validates incoming JSON.
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username',)

class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ('id','post','author','body','created_at')
        read_only_fields = ('id','author','created_at')

class PostSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ('id','title','body','author','created_at','updated_at','comments')
        read_only_fields = ('id','author','created_at','updated_at','comments')
