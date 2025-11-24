from django.shortcuts import render
from .models import Supplement

def supplement_list(request):
    supplements = Supplement.objects.all()
    return render(request, "supplements/supplement_list.html", {"supplements": supplements})
