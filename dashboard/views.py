from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils.timezone import now
from datetime import timedelta

from members.models import Member
from subscriptions.models import Subscription
from payments.models import Payment


@login_required
def dashboard(request):
    today = now().date()
    start_of_month = today.replace(day=1)

    # Stats
    total_members = Member.objects.count()
    active_subscriptions = Subscription.objects.filter(active=True).count()
    total_revenue = Payment.objects.aggregate(total=Sum("amount"))["total"] or 0

    # New members this month
    new_members = Member.objects.filter(join_date__gte=start_of_month).count()

    # Expired subscriptions
    expired_subs = Subscription.objects.filter(end_date__lt=today, active=True).count()

    # Upcoming renewals (next 7 days)
    upcoming_renewals = Subscription.objects.filter(
        end_date__gte=today, end_date__lte=today + timedelta(days=7)
    ).count()

    # Payments this month
    monthly_revenue = Payment.objects.filter(payment_date__gte=start_of_month).aggregate(
        total=Sum("amount")
    )["total"] or 0

    context = {
        "total_members": total_members,
        "active_subscriptions": active_subscriptions,
        "total_revenue": total_revenue,
        "new_members": new_members,
        "expired_subs": expired_subs,
        "upcoming_renewals": upcoming_renewals,
        "monthly_revenue": monthly_revenue,
    }
    return render(request, "dashboard/dashboard.html", context)
