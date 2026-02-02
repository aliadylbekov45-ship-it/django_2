from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Account, Transaction

# Башкы бет
def home(request):
    account = None
    if request.user.is_authenticated:
        account = Account.objects.filter(user=request.user).first()
    return render(request, 'home.html', {'account': account})

# Инвестиция
def invest_page(request):
    return render(request, 'invest.html', {'tips': ["Алтын", "Депозит"]})

# Насыялар (Сиз сураган бөлүм)
def loans_page(request):
    rates = [
        {'name': 'Тез насыя', 'rate': '18%'},
        {'name': 'Бизнес насыя', 'rate': '12%'}
    ]
    return render(request, 'loans.html', {'rates': rates})

def mortgage_page(request):
    # Бул жерде ипотекалык үйлөрдүн тизмеси
    houses = [
        {'title': 'Элитка (Бишкек)', 'price': '55,000$'},
        {'title': 'Жер үй (Ош)', 'price': '75,000$'}
    ]
    return render(request, 'mortgage.html', {'houses': houses})

# Архив
def youth_card_page(request):
    receipts = []
    if request.user.is_authenticated:
        account = Account.objects.filter(user=request.user).first()
        if account:
            receipts = Transaction.objects.filter(account=account).order_by('-timestamp')
    return render(request, 'archive.html', {'receipts': receipts})

# API (Спорт сайты үчүн)
@csrf_exempt
def add_bonus_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            account = Account.objects.get(user_id=data.get('user_id'))
            amount = float(data.get('amount'))
            account.balance += amount
            account.save()
            Transaction.objects.create(account=account, amount=amount, description="API Бонус")
            return JsonResponse({"status": "success", "balance": account.balance})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
    return JsonResponse({"status": "error"}, status=405)