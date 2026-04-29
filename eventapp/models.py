from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=30)
    image = models.ImageField(upload_to='category')
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Event(models.Model):
    category = models.ForeignKey('category', on_delete=models.CASCADE)
    name = models.CharField(max_length=2550)
    description = models.TextField(null=True, blank=True, max_length=255)
    location = models.CharField(max_length=50, default='City,Country')
    maximum_participant = models.PositiveIntegerField(null=True)
    map = models.TextField(null=True, blank=True)
    venue = models.CharField(max_length=300, default='e.g Empowerment Hall 7, 4th floor')
    ticketing = models.DecimalField(max_digits=12, decimal_places=2)
    image1 = models.ImageField(upload_to='events')
    image2 = models.ImageField(upload_to='events', null=True, blank=True)
    date = models.DateTimeField()
    deadline = models.DateField(null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.date}'
    

class Speaker(models.Model):
    name = models.CharField(max_length=250)
    image = models.ImageField(upload_to='events')
    description = models.TextField(null=True, blank=True, max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        pass

 

