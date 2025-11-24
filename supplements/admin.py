from django.contrib import admin
from .models import Supplement

@admin.register(Supplement)
class SupplementAdmin(admin.ModelAdmin):
    list_display = ("name", "price")
