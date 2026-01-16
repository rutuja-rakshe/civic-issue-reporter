from django.db import models

class Issue(models.Model):
    CATEGORY_CHOICES = [
        ('Pothole', 'Pothole'),
        ('Streetlight', 'Streetlight'),
        ('Garbage', 'Garbage'),
    ]

    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('Resolved', 'Resolved'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

