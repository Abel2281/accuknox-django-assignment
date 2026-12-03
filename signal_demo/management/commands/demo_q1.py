from time import sleep

from django.core.management.base import BaseCommand
from django.dispatch import Signal


class Command(BaseCommand):
    help = "Show when a synchronous receiver finishes relative to send()."

    def handle(self, *args, **options):
        signal = Signal()
        events = []

        def record(event):
            events.append(event)
            self.stdout.write(event)

        def receive(sender, **kwargs):
            record("Receiver started")
            sleep(0.2)
            record("Receiver finished")

        signal.connect(receive)
        record("Caller before send")
        signal.send(sender=Command)
        record("Caller after send")
        assert events == [
            "Caller before send",
            "Receiver started",
            "Receiver finished",
            "Caller after send",
        ]
