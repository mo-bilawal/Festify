from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class Booking(models.Model):
    PACKAGE_CHOICES = [
        ('Corporate', 'Corporate'),
        ('Wedding', 'Wedding'),
        ('Party', 'Party'),
        ('Concert', 'Concert'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=100)
    address = models.TextField()
    date = models.DateField()
    package = models.CharField(max_length=20, choices=PACKAGE_CHOICES)
    message = models.TextField(max_length=10000)

    def __str__(self):
        return f"{self.name} - {self.package}"

# User Manager
class UserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None):
        if not email:
            raise ValueError("Users must have an email address")
        user = self.model(email=self.normalize_email(email), full_name=full_name)
        user.set_password(password)
        user.save(using=self._db)
        return user

# Regular User
class UserProfile(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)  # Stored hashed

    def __str__(self):
        return self.email

# Admin User
class AdminProfile(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)  # Stored hashed

    def __str__(self):
        return self.email
