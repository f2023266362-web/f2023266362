from django.db import models

from portfolio_core.base_models import DateRangeModel, SortableModel


class Education(SortableModel, DateRangeModel):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "education"
        ordering = ["display_order", "-start_date"]

    def __str__(self):
        return f"{self.degree} — {self.institution}"
