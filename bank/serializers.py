from rest_framework import serializers
from .models import Account, Transaction


class AccountSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Account
        fields = ['id', 'username', 'balance']


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['id', 'to', 'amount', 'date']
        read_only_fields = ['date']


class TransferRequestSerializer(serializers.Serializer):
    to = serializers.CharField(max_length=100)
    amount = serializers.IntegerField(min_value=1)
