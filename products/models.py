from django.db import models

# Create your models here.


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('cake','Cake'),
        ('pastry','Pastry'),
        ('bread','Bread')
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name