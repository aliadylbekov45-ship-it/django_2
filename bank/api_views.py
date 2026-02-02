from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from .models import Account, Transaction
from .serializers import AccountSerializer, TransactionSerializer, TransferRequestSerializer


@extend_schema(summary='Менин эсебим', responses={200: AccountSerializer})
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_account(request):
    """Текущий счёт пользователя."""
    try:
        account = Account.objects.get(user=request.user)
    except Account.DoesNotExist:
        return Response({'detail': 'Счёт не найден.'}, status=status.HTTP_404_NOT_FOUND)
    serializer = AccountSerializer(account)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_transactions(request):
    """Список переводов текущего пользователя."""
    try:
        account = Account.objects.get(user=request.user)
    except Account.DoesNotExist:
        return Response({'detail': 'Счёт не найден.'}, status=status.HTTP_404_NOT_FOUND)
    transactions = Transaction.objects.filter(account=account).order_by('-date')[:50]
    serializer = TransactionSerializer(transactions, many=True)
    return Response(serializer.data)


@extend_schema(summary='Которуу жасоо', request=TransferRequestSerializer, responses={201: None})
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_transfer(request):
    """Выполнить перевод."""
    try:
        account = Account.objects.get(user=request.user)
    except Account.DoesNotExist:
        return Response({'detail': 'Счёт не найден.'}, status=status.HTTP_404_NOT_FOUND)

    serializer = TransferRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    to = serializer.validated_data['to']
    amount = serializer.validated_data['amount']

    if amount > account.balance:
        return Response(
            {'detail': 'Жеткиликтүү эмес сумма.', 'balance': account.balance},
            status=status.HTTP_400_BAD_REQUEST
        )

    account.balance -= amount
    account.save()
    tx = Transaction.objects.create(account=account, to=to, amount=amount)
    tx_serializer = TransactionSerializer(tx)
    return Response(
        {'detail': 'Которуу ийгиликтүү.', 'transaction': tx_serializer.data, 'new_balance': account.balance},
        status=status.HTTP_201_CREATED
    )
