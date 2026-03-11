"""Notification service to abstract sending notifications."""

class NotificationService:
    def notify(self, channel: str, recipient: str, message: str):
        print(f"Notify {recipient} via {channel}: {message}")
        return True
