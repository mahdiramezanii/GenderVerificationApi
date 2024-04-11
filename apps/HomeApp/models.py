from django.db import models

class GenderDetectionModels(models.Model):
    image=models.FileField(upload_to="images/")
    face=models.TextField()
