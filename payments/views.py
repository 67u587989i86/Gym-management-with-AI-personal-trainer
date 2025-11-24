from django.shortcuts import render
from .models import Payment


def payment_list(request):
    """Show all payments"""
    payments = Payment.objects.all().order_by("-payment_date")
    return render(request, "payments/payment_list.html", {"payments": payments})


def payment_detail(request, pk):
    """Show details of a single payment"""
    payment = Payment.objects.get(pk=pk)
    return render(request, "payments/payment_detail.html", {"payment": payment})
