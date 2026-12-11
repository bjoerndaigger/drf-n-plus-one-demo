from django.urls import path

from .views import BooksListAPIView, AuthorsListAPIView

urlpatterns = [
    path('books/', BooksListAPIView.as_view()),
    path('authors/', AuthorsListAPIView.as_view())
]
