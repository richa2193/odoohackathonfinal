from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_default_groups(sender, **kwargs):
    from django.contrib.auth.models import Group
    from .models import User
    
    # Create groups for each role
    for role_code, role_name in User.Role.choices:
        Group.objects.get_or_create(name=role_name)

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        post_migrate.connect(create_default_groups, sender=self)
