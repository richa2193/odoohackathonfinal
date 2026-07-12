from django.db import models

class BaseModel(models.Model):
    """
    Abstract base model that includes `created_at` and `updated_at` timestamps.
    All other models should inherit from this.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
