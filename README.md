# Ex 02 Django ORM Web Application

## AIM

To develop a Django application for managing food orders using Django ORM and
the built-in Django Admin interface.

## DESIGN STEPS

### STEP 1:
Clone <https://github.com/deebanbhaskar/ORM.git> and open the project folder
in VS Code.

### STEP 2:
If `env1` does not exist, create it. Then activate it and verify Django is
available. The `env1/` directory is ignored by Git.

Run the first command only if `env1` does not already exist:

```powershell
python -m venv env1
.\env1\Scripts\Activate.ps1
python -m django --version
```

### STEP 3:
Create and apply the database migrations.

```powershell
python manage.py migrate
```

The initial data migration adds five sample food orders only when the database
does not already contain any orders.

### STEP 4:
Create an administrator account and start the development server.

```powershell
python manage.py createsuperuser
python manage.py runserver
```

### STEP 5:
Open <http://127.0.0.1:8000/admin/> and sign in to create, edit, search, and
delete food orders.

## PROGRAM

### `foodapp/models.py`

```python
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
```

### `foodapp/admin.py`

```python
from django.contrib import admin

from .models import FoodOrder


@admin.register(FoodOrder)
class FoodOrderAdmin(admin.ModelAdmin):
    list_display = (
        "customer_name",
        "food_name",
        "quantity",
        "price",
        "order_date",
        "total_price",
    )
    list_filter = ("order_date", "food_name")
    search_fields = ("customer_name", "food_name")
    readonly_fields = ("order_date", "total_price")
    fields = (
        "customer_name",
        "food_name",
        "quantity",
        "price",
        "order_date",
        "total_price",
    )

    @admin.display(description="Total price")
    def total_price(self, obj):
        return obj.total_price
```

## OUTPUT

The Django Admin site displays food orders with customer name, food item,
quantity, item price, order date, and calculated total price. The total is
calculated for each order and is not stored as a database field.

## RESULT

Thus, the Django ORM Food Order Management application was created and can be
run locally using Django's built-in Admin interface.

## CHECKS AND TESTS

Run the Django system check and application tests with:

```powershell
python manage.py check
python manage.py test
```
