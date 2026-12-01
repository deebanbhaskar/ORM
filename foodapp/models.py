from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class FoodOrder(models.Model):
    customer_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    order_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-order_date", "-id")

    @property
    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.customer_name} - {self.food_name}"
