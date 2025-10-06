from email.policy import default

from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(max_length=512)
    body = models.TextField()
    pages = models.IntegerField(default=3)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    author = models.CharField(max_length=60)


    def __str__(self):
        return self.title



class Contact(models.Model):
    full_name = models.CharField(max_length=500)
    email = models.EmailField()
    phone_number = models.CharField(max_length=50)
    created_at = models.DateTimeField()

    def __str__(self):
        return self.full_name

