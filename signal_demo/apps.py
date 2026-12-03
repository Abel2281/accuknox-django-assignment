from django.apps import AppConfig


class SignalDemoConfig(AppConfig):
    name = "signal_demo"

    def ready(self):
        from . import signals  # Register the post_save receiver.
