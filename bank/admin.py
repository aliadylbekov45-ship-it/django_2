from django.contrib import admin
from .models import Account, Transaction  # Сизде бар моделдерди гана калтырдык

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('user', 'card_number', 'balance')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('account', 'amount', 'description', 'timestamp')
