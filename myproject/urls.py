from .views import (
    BookListApiView,
    BookCreateAPIView,
    BookUpdateAPIView,
    BookDeleteAPIView,
    ContactListAPIView,
    ContactCreateAPIView,
    ContactUpdateAPIView,
    ContactDeleteAPIView,
)
from django.urls import path, include

urlpatterns = [
    path('books/', BookListApiView.as_view(), name='books/'),
    path('books/create/', BookCreateAPIView.as_view(), name='books_create'),
    path('books/update/<int:pk>/',BookUpdateAPIView.as_view(), name='books_update'),
    path('books/delete/<int:pk>/', BookDeleteAPIView.as_view(), name='books_delete'),
    path('contact/', ContactListAPIView.as_view(), name='contact'),
    path('contact/create/<int:pk>', ContactCreateAPIView.as_view(), name='contact_create'),
    path('contact/update/<int:pk>', ContactUpdateAPIView.as_view(), name='contact_update'),
    path('contact/delete/<int:pk>', ContactDeleteAPIView.as_view(), name='contact_delete'),



]