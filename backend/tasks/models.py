from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Task(models.Model):
    title = models.CharField(max_length=200)
    duedate = models.DateField()
    estimatedhours = models.PositiveIntegerField(default=1)
    importance = models.IntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    dependencies = models.ManyToManyField('self', symmetrical=False, blank=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

class TaskFeedback(models.Model):
    task_id = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    user_preferred_score = models.FloatField()
    algorithm_score = models.FloatField()
    strategy_used = models.CharField(max_length=50)
    feedback_type = models.CharField(max_length=50, choices=[
        ('too_high', 'Too High'),
        ('too_low', 'Too Low'),
        ('correct', 'Correct')
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Feedback for {self.title}: {self.feedback_type}"
