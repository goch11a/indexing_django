from rest_framework import serializers
from .models import Categori, Post, Comment


class CategoriSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Categori
        read_only_fields = ('author',)
        

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Post
        read_only_fields = ('author',)

    def create(self, validate_data):
        validate_data['author'] = self.context['request'].user

        return super().create(validate_data) 

class PostCreatedAtSerializer(serializers.ModelSerializer):
    class Meta:
        fields = ['created_at']
        model = Post


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'        
        model = Comment
        read_only_fields = ('author',)
