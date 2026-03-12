from django.shortcuts import render
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated

from .models import Post, Comment, Category, Tag
from .serializers import CategorySerializer, TagSerializer, CommentSerializer, PostSerializer, UserRegisterSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet
from django.contrib.auth.models import User
from rest_framework.pagination import PageNumberPagination
from rest_framework.generics import CreateAPIView

class UserRegisterView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = (AllowAny,)



class PostPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    total_pages = 50



class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class TagViewSet(ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'content', 'author__username']
    ordering_fields = ['created_at','title','content']
    pagination_class = PostPagination


class CommentPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    total_pages = 50


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['post__title', 'content', 'author__username']
    ordering_fields = ['created_at','content','author__username']
    pagination_class = CommentPagination

# Create your views here.
