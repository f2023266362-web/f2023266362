from django.db import models

from portfolio_core.base_models import SortableModel


class Project(SortableModel):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    project_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    technologies = models.CharField(max_length=300, blank=True)
    completed_date = models.DateField(blank=True, null=True)

    class Meta:
        ordering = ["display_order", "-completed_date", "title"]

    def __str__(self):
        return self.title
