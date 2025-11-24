from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from members.models import Member
from subscriptions.models import Subscription
from django.contrib.auth import get_user_model
from datetime import date
import random
import string

User = get_user_model()


def signup(request):
    error = ""
    if request.method == "POST":
        email = request.POST.get("email")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")

        if User.objects.filter(email=email).exists():
            error = "Email already registered."
        else:
            # Generate a random password
            random_password = ''.join(random.choices(string.ascii_letters + string.digits, k=12))

            # Create the user
            user = User.objects.create_user(email=email, password=random_password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            # Create the member profile
            Member.objects.create(
                email=email,
                first_name=first_name,
                last_name=last_name
            )

            # Authenticate to set backend properly
            user = authenticate(request, email=email, password=random_password)
            login(request, user)
            return redirect("member_dashboard")

    return render(request, "accounts/signup.html", {"error": error})


def member_login(request):
    error = ""
    if request.method == "POST":
        email = request.POST.get("email")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            error = "No account found. Please signup first."
        else:
            if user.is_superuser:
                return redirect("/admin/")
            
            # For members, login without password safely
            user.backend = "django.contrib.auth.backends.ModelBackend"
            login(request, user)
            return redirect("member_dashboard")

    return render(request, "accounts/login.html", {"error": error})


@login_required
def member_dashboard(request):
    user_email = request.user.email
    try:
        member = Member.objects.get(email=user_email)
        subscription = Subscription.objects.filter(member=member, active=True).first()
        days_left = (subscription.end_date - date.today()).days if subscription else 0
    except Member.DoesNotExist:
        member = None
        subscription = None
        days_left = 0

    context = {
        "member": member,
        "subscription": subscription,
        "days_left": days_left
    }

    return render(request, "accounts/member_dashboard.html", context)


@login_required
def member_logout(request):
    logout(request)
    return redirect("member_login")
