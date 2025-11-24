from django.db import models
from members.models import Member
from subscriptions.models import Subscription

class Payment(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    subscription = models.ForeignKey(Subscription, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    method = models.CharField(max_length=50, choices=[
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('online', 'Online Transfer')
    ])

    def __str__(self):
        return f"{self.member} - {self.amount} on {self.payment_date}"
