from django.db import models

class SecurityLog(models.Model):
    title = models.CharField(max_length=100)
    severity = models.CharField(max_length=20, default='INFO')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.severity}] {self.title}"
