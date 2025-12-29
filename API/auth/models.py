from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    is_seller = models.BooleanField(default=False)
    is_buyer = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.is_seller:
            self.is_buyer = False
        else:
            self.is_buyer = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({'Seller' if self.is_seller else 'Buyer'})"