import random
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        DISPATCHER = 'DISPATCHER', 'Dispatcher'
        MANAGER = 'MANAGER', 'Fleet Manager'
        DRIVER = 'DRIVER', 'Driver'
        SAFETY = 'SAFETY', 'Safety Officer'
        FINANCIAL = 'FINANCIAL', 'Financial Analyst'
        
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.DISPATCHER,
        help_text='Primary role for the user.'
    )

class OTPVerification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='otp_codes')
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = f"{random.randint(100000, 999999)}"
        if not self.expires_at:
            # OTP expires in 10 minutes
            self.expires_at = timezone.now() + timedelta(minutes=10)
        super().save(*args, **kwargs)

    def is_valid(self):
        return not self.is_used and timezone.now() < self.expires_at

    def __str__(self):
        return f"OTP for {self.user.username} ({self.code})"
