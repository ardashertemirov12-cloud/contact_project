from .views import (
    ContactListAPIView,
    ContactCreateAPIView,
    ContactUpdateAPIView,
    ContactDeleteAPIView,
    ContactMixed,
    ContactRetrieve,
)
from django.urls import path, include

urlpatterns = [
    path('contact/', ContactListAPIView.as_view(), name='contact'),
    path('contact/create/<int:pk>', ContactCreateAPIView.as_view(), name='contact_create'),
    path('contact/update/<int:pk>', ContactUpdateAPIView.as_view(), name='contact_update'),
    path('contact/delete/<int:pk>', ContactDeleteAPIView.as_view(), name='contact_delete'),
    path('contact/mixed/<int:pk>', ContactMixed.as_view(), name='contact_mixed'),
    path('contact/<int:pk>', ContactRetrieve.as_view())



]