from rest_framework import serializers
from .models import Blog,Comments


class CommentsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comments
        fields = '__all__'


class BlogSerializer(serializers.ModelSerializer):
    comment = CommentsSerializer (many=True,read_only=True)
    class Meta:
        model = Blog
        fields = '__all__'



