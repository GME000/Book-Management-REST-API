from rest_framework import viewsets, permissions
from .models import Book
from .serializers import BookSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    filterset_fields = ['category', 'author']
    search_fields = ['title', 'author']
    ordering_fields = ['title', 'price', 'published_date']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
