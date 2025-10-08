
from django.db import models




class Contact(models.Model):
    full_name = models.CharField(max_length=500)
    email = models.EmailField()
    phone_number = models.CharField(max_length=50)
    created_at = models.DateTimeField()

    def __str__(self):
        return self.full_name

