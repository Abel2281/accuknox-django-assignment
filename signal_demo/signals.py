from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import AuditRecord, CallerRecord


@receiver(post_save, sender=CallerRecord, dispatch_uid="signal_demo.audit_creation")
def audit_creation(sender, instance, created, raw, using, **kwargs):
    if created and not raw:
        AuditRecord.objects.using(using).create(caller_id=instance.pk)
