from django.db import models

class User(models.Model):
    full_name  = models.CharField(max_length=100)
    email      = models.EmailField(unique=True)
    password   = models.CharField(max_length=255)
    phone      = models.CharField(max_length=15, blank=True)
    address    = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users'

class Admin(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)

    class Meta:
        db_table = 'admin'

class QADataset(models.Model):
    tag      = models.CharField(max_length=100)
    pattern  = models.TextField()
    response = models.TextField()
    keywords = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = 'qa_dataset'