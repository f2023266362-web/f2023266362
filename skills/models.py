from django.db import models

from portfolio_core.base_models import SortableModel


class Skill(SortableModel):
    CATEGORY_CHOICES = [
        ("frontend", "Frontend"),
        ("backend", "Backend"),
        ("database", "Database"),
        ("devops", "DevOps"),
        ("tools", "Tools"),
        ("other", "Other"),
    ]
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
        ("expert", "Expert"),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="other")
    proficiency = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="intermediate")

    class Meta:
        ordering = ["display_order", "category", "name"]

    def __str__(self):
        return self.name
