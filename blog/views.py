from rest_framework import generics
from .models import Post, Categori, Comment
from .serializers import PostSerializer, CategoriSerializer, CommentSerializer, PostCreatedAtSerializer
from django.core.cache import cache
from rest_framework.response import Response
from rest_framework.views import APIView

class CategoriList(generics.ListCreateAPIView):
    queryset = Categori.objects.all()
    serializer_class = Categori

class Categoridetals(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categori.objects.all()
    serializer_class = CategoriSerializer

class PostList(APIView):

    def get(self, request):
        posts = cache.get("posts")

        if posts:
            print("CACHE HIT")
            return Response(posts)

        print("CACHE MISS")

        posts = list(
            Post.objects.values("id", "title")
        )
        
        cache.set("posts", posts, timeout=60)
        print("VIEW IS RUNNING")
        print("CACHE SAVED")
        return Response(posts)

    # queryset = Post.objects.all()
    # serializer_class = PostSerializer

class PostDetals(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer 

class PostCreatedAtList(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostCreatedAtSerializer     

class CommentList(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer         

class Commentdetals(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer     