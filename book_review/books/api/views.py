from rest_framework.response import Response
from rest_framework.generics import CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from books.models import Book
from books.api.serializers import BookSerializer
from rest_framework.pagination import LimitOffsetPagination



class BooksCreateView(CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookSerializer
    queryset = Book.objects.all()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class BooksListView(ListAPIView):
    permission_classes = [AllowAny]
    serializer_class = BookSerializer
    queryset = Book.objects.all()
    pagination_class = LimitOffsetPagination  

    # def get(self, request, *args, **kwargs):
    #     books = self.get_queryset()
    #     serializer = self.get_serializer(books, many=True)
    #     return Response(serializer.data, status=status.HTTP_200_OK)