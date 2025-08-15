from django.db import models

class Product(models.Model):

    id = models.AutoField(primary_key=True)
    name = models.CharField(null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.CharField(null=True)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    description = models.TextField(null=True)

    def __str__(self):
        return self.name


