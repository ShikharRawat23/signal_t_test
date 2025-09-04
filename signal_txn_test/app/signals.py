from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Main, Log

@receiver(post_save, sender=Main)
def create_log(sender, instance, created, **kwargs):
    if created:
        Log.objects.create(message=f"Main object {instance.name} created")
