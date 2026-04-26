from django.urls import path
from . import views

urlpatterns = [
    path("books/", views.BooksCreateView.as_view(), name="books-create"),
    path("books/list/", views.BooksListView.as_view(), name="books-list"),
]