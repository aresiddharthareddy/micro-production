from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    poster = models.URLField()  # We'll use real poster URLs
    cast = models.TextField()
    director = models.CharField(max_length=100)
    total_budget = models.IntegerField()  # in lakhs
    raised = models.IntegerField(default=0)

    def percentage(self):
        return (self.raised / self.total_budget) * 100 if self.total_budget else 0