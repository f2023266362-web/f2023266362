from django.db import models

from portfolio_core.base_models import DateRangeModel, SortableModel


class Experience(SortableModel, DateRangeModel):
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=150)
    location = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    technologies = models.CharField(max_length=300, blank=True)

    class Meta:
        verbose_name_plural = "experience"
        ordering = ["display_order", "-start_date"]

    def __str__(self):
        return f"{self.position} at {self.company}"
