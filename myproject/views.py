


from django.shortcuts import render, get_object_or_404
from .models import Contact
from .serializers import ContactSerializer
from rest_framework.generics import ListAPIView,  CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response


class ContactListAPIView(APIView):
    def get(self, request):
        try:
            contacts = Contact.objects.all()
            serializer = ContactSerializer(contacts, many=True)
            return Response(serializer.data)
        except:
            return Response({"status": "Something went wrong..."})


class ContactCreateAPIView(APIView):
    def post(self, request):
        malumotlar = request.data
        serializer = ContactSerializer(data=malumotlar)
        if serializer.is_valid():
            serializer.save()
            info = {
                "status": "User added succesfully",
                "": serializer.data
            }
            return Response(info)
        else:
            return Response({"status": "Something went wrong..."})


class ContactUpdateAPIView(APIView):
    def put(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status": "Bunday IDli kontakt mavjud emas"})

    def patch(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status": "Bunday IDli kontakt mavjud emas"})


class ContactDeleteAPIView(APIView):
    def delete(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return Response({"status": "Contact deleted successfully"})


class ContactRetrieve(APIView):
    def get(self, request, pk):
        contact_detail = get_object_or_404(Contact, pk=pk)
        serializer = ContactSerializer(contact_detail)
        return Response(serializer.data)


class ContactMixed(APIView):
    def get(self, request, pk):
        contact_detail = get_object_or_404(Contact, pk=pk)
        serializer = ContactSerializer(contact_detail)
        return Response(serializer.data)

    def delete(self, request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return Response({"status": "Contact deleted successfully"})

    def put(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status": "Bunday IDli kontakt mavjud emas"})

    def patch(self, request, pk):
        try:
            contact = Contact.objects.get(pk=pk)
            serializer = ContactSerializer(contact, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            else:
                return Response({"status": "serializer is not available"})
        except:
            return Response({"status": "Bunday IDli kontakt mavjud emas"})
