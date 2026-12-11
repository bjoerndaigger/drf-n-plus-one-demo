from django.urls import path

from .views import BooksListAPIView, AuthorsListAPIView, AuthorBookCountListAPIView

urlpatterns = [
    path('books/', BooksListAPIView.as_view()),
    path('authors/', AuthorsListAPIView.as_view()),
    path('authors/book-count/', AuthorBookCountListAPIView.as_view()),
]
