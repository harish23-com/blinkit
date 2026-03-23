from django.db import models
from django.contrib.auth.models import User


# MODEL 1: Product
class Product(models.Model):
    name    = models.CharField(max_length=200)
    price   = models.DecimalField(max_digits=8, decimal_places=2)
    image   = models.ImageField(upload_to='products/', blank=True, null=True)
    stock   = models.PositiveIntegerField(default=10)

    def __str__(self):
        return self.name


# MODEL 2: Order  (one row per product ordered)
class Order(models.Model):
    STATUS = [('Pending', 'Pending'), ('Delivered', 'Delivered')]

    user       = models.ForeignKey(User, on_delete=models.CASCADE)
    product    = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity   = models.PositiveIntegerField(default=1)
    status     = models.CharField(max_length=20, choices=STATUS, default='Pending')
    ordered_at = models.DateTimeField(auto_now_add=True)

    def total(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.user.username} → {self.product.name}"
