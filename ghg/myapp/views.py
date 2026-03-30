from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Expense

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Проверка пустых полей
        if not username or not password:
            return render(request, 'register.html', {'error': 'Заполните все поля'})

        # Проверка, что пользователь уже существует
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Пользователь уже существует'})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('profile')

    return render(request, 'register.html')


@login_required
def profile(request):
    if request.method == 'POST':
        amount = request.POST.get('amount')
        category = request.POST.get('category')

        # Проверка на пустые поля и корректное число
        if amount and category:
            try:
                amount = int(amount)
                Expense.objects.create(
                    user=request.user,
                    amount=amount,
                    category=category
                )
            except ValueError:
                return render(request, 'profile.html', {
                    'expenses': Expense.objects.filter(user=request.user),
                    'total': sum(exp.amount for exp in Expense.objects.filter(user=request.user)),
                    'error': 'Введите корректную сумму'
                })

    expenses = Expense.objects.filter(user=request.user)
    total = sum(exp.amount for exp in expenses)

    return render(request, 'profile.html', {
        'expenses': expenses,
        'total': total
    })