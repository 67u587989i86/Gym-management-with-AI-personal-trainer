from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import MembershipPlan, Subscription
from members.models import Member
from datetime import date, timedelta

# Existing view to list plans (for reference)
def plan_list(request):
    plans = MembershipPlan.objects.all()
    return render(request, "subscriptions/plan_list.html", {"plans": plans})

# New view: Buy a subscription for logged-in member
@login_required
def buy_subscription(request):
    user_email = request.user.email
    member = Member.objects.get(email=user_email)

    plans = MembershipPlan.objects.all()
    current_subscription = Subscription.objects.filter(member=member, active=True).first()

    if request.method == "POST":
        plan_id = request.POST.get("plan_id")
        try:
            plan = MembershipPlan.objects.get(id=plan_id)
        except MembershipPlan.DoesNotExist:
            plan = None

        if plan:
            # Deactivate any previous subscriptions
            Subscription.objects.filter(member=member, active=True).update(active=False)
            end_date = date.today() + timedelta(days=plan.duration_months*30)
            Subscription.objects.create(
                member=member,
                plan=plan,
                start_date=date.today(),
                end_date=end_date,
                active=True
            )
            return redirect("member_dashboard")

    context = {
        "plans": plans,
        "subscription": current_subscription
    }
    return render(request, "subscriptions/buy_subscription.html", context)
