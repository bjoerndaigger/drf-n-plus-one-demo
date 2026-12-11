from rest_framework import serializers
from ..models import Book, Author


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.name', read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author_name']


class AuthorSerializer(serializers.ModelSerializer):
    books = serializers.StringRelatedField(many=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'books']


class AuthorBookCountSerializer(serializers.ModelSerializer):
    # Reads the number that the database already counted (see annotate in the view).
    # No extra query here.
    book_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'book_count']
