import threading

from django.core.management.base import BaseCommand
from django.dispatch import Signal


class Command(BaseCommand):
    help = "Compare the caller and synchronous receiver thread IDs."

    def handle(self, *args, **options):
        signal = Signal()

        def receive(sender, **kwargs):
            return threading.get_ident()

        signal.connect(receive)
        caller_id = threading.get_ident()
        [(_, receiver_id)] = signal.send(sender=Command)
        self.stdout.write(f"Caller thread ID: {caller_id}")
        self.stdout.write(f"Receiver thread ID: {receiver_id}")
        assert caller_id == receiver_id
