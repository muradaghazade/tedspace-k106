from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=325)
    description = models.CharField(max_length=1500)
    text = models.TextField()
    image = models.ImageField(upload_to='blog/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Partner(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='partner/')

    def __str__(self):
        return self.title
    
class Contact(models.Model):
    name = models.CharField(max_length=255)
    surname = models.CharField(max_length=255)
    email = models.EmailField(null=True, blank=True)
    position = models.CharField(max_length=255, null=True, blank=True)
    company = models.CharField(max_length=255, null=True, blank=True)
    country = models.CharField(max_length=255, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} {self.surname}, message #{self.id}"