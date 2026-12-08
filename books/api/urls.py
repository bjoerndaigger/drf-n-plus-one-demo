from django.urls import path

from .views import BooksListAPIView

urlpatterns = [
    path('books/', BooksListAPIView.as_view())
]
