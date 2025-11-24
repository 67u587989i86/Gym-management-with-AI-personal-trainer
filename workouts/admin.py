from django.contrib import admin
from .models import WorkoutPlan, Exercise

class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1

@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):
    list_display = ("title",)
    inlines = [ExerciseInline]

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ("name", "plan", "sets", "reps", "completed")
