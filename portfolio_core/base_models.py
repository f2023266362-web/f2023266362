from django.db import models


class SortableModel(models.Model):
    """Lower display_order values show up first on the page."""

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True


class DateRangeModel(models.Model):
    """A start date, optional end date, and a flag for ongoing entries."""

    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    is_current = models.BooleanField(default=False, help_text="Check if this is still ongoing.")

    class Meta:
        abstract = True

    @property
    def period(self):
        """Example: Jan 2020 — Present"""
        start = self.start_date.strftime("%b %Y")
        if self.is_current:
            end = "Present"
        elif self.end_date:
            end = self.end_date.strftime("%b %Y")
        else:
            end = "—"
        return f"{start} — {end}"
