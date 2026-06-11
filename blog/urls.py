from django.urls import path
from .views import *

urlpatterns = [
    path('post/', PostList.as_view()),
    path('post_detail/<int:pk>/', PostDetals.as_view()),
    path('post_created_at/', PostCreatedAtList.as_view()),
    path('category/', CategoriList.as_view()),
    path('category_detals/<int:pk>/', Categoridetals.as_view()),
    path('comment/', CommentList.as_view()),
    path('comment_detals/<int:pk>/', Commentdetals.as_view()),
]
