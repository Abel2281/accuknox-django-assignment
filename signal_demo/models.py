import uuid

from django.db import models


class CallerRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class AuditRecord(models.Model):
    caller = models.OneToOneField(CallerRecord, on_delete=models.CASCADE)
