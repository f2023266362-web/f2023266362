from django.db import models


class Bio(models.Model):
    full_name = models.CharField(max_length=150)
    headline = models.CharField(max_length=200)
    summary = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, blank=True)
    profile_photo = models.ImageField(upload_to="bio/", blank=True, null=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "bios"
        ordering = ["-is_active", "-updated_at"]

    def __str__(self):
        return self.full_name

    @classmethod
    def get_current(cls):
        return cls.objects.filter(is_active=True).first()
