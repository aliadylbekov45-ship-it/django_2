def create_account(sender, instance, created, **kwargs):
    from .models import Account  # Моделди ушул жерде чакырыңыз
    if created:
        Account.objects.create(user=instance)