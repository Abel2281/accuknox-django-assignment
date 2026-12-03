from uuid import uuid4

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from signal_demo.models import AuditRecord, CallerRecord


class DemoFailure(Exception):
    """Deliberately raised after both inserts."""


class Command(BaseCommand):
    help = "Compare rollback, commit and autocommit for two signal-related writes."

    def check_rows(self, label, caller_id, expected):
        caller = CallerRecord.objects.filter(pk=caller_id).exists()
        audit = AuditRecord.objects.filter(caller_id=caller_id).exists()
        self.stdout.write(f"{label}: caller={caller}, audit={audit}")
        assert (caller, audit) == (expected, expected)

    def handle(self, *args, **options):
        if not transaction.get_autocommit():
            raise CommandError("Run demo_q3 with autocommit enabled.")

        rollback_id, commit_id, autocommit_id = uuid4(), uuid4(), uuid4()
        try:
            try:
                with transaction.atomic():
                    CallerRecord.objects.create(pk=rollback_id)
                    self.check_rows("Inside atomic", rollback_id, True)
                    raise DemoFailure
            except DemoFailure:
                self.check_rows("After rollback", rollback_id, False)

            with transaction.atomic():
                CallerRecord.objects.create(pk=commit_id)
            self.check_rows("After commit", commit_id, True)

            try:
                CallerRecord.objects.create(pk=autocommit_id)
                raise DemoFailure
            except DemoFailure:
                self.check_rows("After autocommit exception", autocommit_id, True)
        finally:
            CallerRecord.objects.filter(
                pk__in=[rollback_id, commit_id, autocommit_id]
            ).delete()
