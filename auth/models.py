"""
Auth module - JWT authentication.

Uses django-rest-framework-simplejwt for token management.
Z""

from django.contrib.auth.models abstractuser, base_user_manager
from django.db import models


class UserManager(base_user_manager):
    def create_user(self, email, password=None, **fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **fields)
        user.set_password(password)
        user.save()
        return user


class User(abstractuser):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return self.email
