from rest_framework import serializers
from .models import Category, Tag, Comment, Post
from django.contrib.auth.models import User

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password')

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name')

class CommentSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()
    author_name = serializers.SerializerMethodField()


    class Meta:
        model = Comment
        fields = ('id', 'author', 'author_name', 'content', 'post', 'replies', 'parent', 'created_at')

    def get_replies(self, obj):
        comments = obj.replies.all()
        serializer = CommentSerializer(comments, many=True)
        return serializer.data

    def get_author_name(self, obj):
        return obj.author.username


class PostSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    tags = serializers.PrimaryKeyRelatedField(queryset=Tag.objects.all(), many=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'author', 'category', 'tags', 'content', 'comments', 'created_at')
