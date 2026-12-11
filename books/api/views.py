from rest_framework import generics

from ..models import Book, Author
from .serializers import BookSerializer, AuthorSerializer, AuthorBookCountSerializer


class BooksListAPIView(generics.ListAPIView):
    # N+1 problem: BookSerializer reads book.author.name for every book, but
    # this queryset does not load authors. Result: 1 query for the books plus
    # 1 query per book for its author.
    # queryset = Book.objects.all()

    # Fix: select_related('author') adds a JOIN, so the authors are loaded
    # together with the books. Result: 1 query in total instead of 1 + N.
    queryset = Book.objects.select_related('author')

    serializer_class = BookSerializer


class AuthorsListAPIView(generics.ListAPIView):
    # Slow version: the books of every author are loaded one by one (1 + N queries).
    # queryset = Author.objects.all()

    # Fast version: prefetch_related loads all books in one extra query
    # and hands them to the right authors. That is 2 queries in total,
    # no matter how many authors there are.
    # (select_related does not work here, because one author has many books.)
    queryset = Author.objects.prefetch_related('books')

    serializer_class = AuthorSerializer


class AuthorBookCountListAPIView(generics.ListAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorBookCountSerializer
