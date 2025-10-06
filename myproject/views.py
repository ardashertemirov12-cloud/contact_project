from django.shortcuts import render
from .serializers import BookSerializer, ContactSerializer
from .models import Book, Contact
from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView



class BookListApiView(ListAPIView):
    """It's about Book view. """
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookCreateAPIView(CreateAPIView):
    """It's about Book view. """
    queryset = Book.objects.all()
    serializer_class = BookSerializer



class BookUpdateAPIView(UpdateAPIView):
    """It's about Book view. """
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDeleteAPIView(DestroyAPIView):
    """It's about Book view."""
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class ContactListAPIView(ListAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class ContactCreateAPIView(CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class ContactUpdateAPIView(UpdateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactDeleteAPIView(DestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


