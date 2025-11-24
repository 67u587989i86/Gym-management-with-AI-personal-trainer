from django.db import models
from django.utils import timezone
from members.models import Member   # link subscription to a gym member

class MembershipPlan(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration_months = models.PositiveIntegerField()

    discount_percentage = models.PositiveIntegerField(default=0)  # 0–100
    discount_type = models.CharField(
        max_length=50,
        choices=[
            ("none", "No Discount"),
            ("festive", "Festive Offer"),
            ("regular", "Regular Member Offer"),
            ("special", "Special Promotion"),
        ],
        default="none"
    )

    def final_price(self):
        if self.discount_percentage > 0:
            return self.price - (self.price * self.discount_percentage / 100)
        return self.price

    def __str__(self):
        return f"{self.name} - ${self.final_price():.2f}"


class Subscription(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    plan = models.ForeignKey(MembershipPlan, on_delete=models.CASCADE)
    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.member.first_name} {self.member.last_name} - {self.plan.name} ({'Active' if self.active else 'Expired'})"
