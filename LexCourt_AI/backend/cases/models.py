from django.db import models
class Case(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    mode=models.CharField(max_length=20)
    arguments=models.JSONField(default=list)
    judgment=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    completed_at=models.DateTimeField(null=True,blank=True)
