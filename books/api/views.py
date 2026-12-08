from rest_framework import generics

from ..models import Book
from .serializers import BookSerializer


class BooksListAPIView(generics.ListAPIView):
    # N+1 problem: BookSerializer reads book.author.name for every book, but
    # this queryset does not load authors. Result: 1 query for the books plus
    # 1 query per book for its author.
    queryset = Book.objects.all()
    serializer_class = BookSerializer
