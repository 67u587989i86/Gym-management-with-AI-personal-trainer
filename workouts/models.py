from django.db import models

class WorkoutPlan(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class Exercise(models.Model):
    plan = models.ForeignKey(WorkoutPlan, related_name="exercises", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    sets = models.PositiveIntegerField(default=3)
    reps = models.PositiveIntegerField(default=10)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.sets}x{self.reps})"
