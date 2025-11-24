from django.shortcuts import render
from .models import WorkoutPlan

def workout_list(request):
    plans = WorkoutPlan.objects.all()
    return render(request, "workouts/workout_list.html", {"plans": plans})
