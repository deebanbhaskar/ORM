from decimal import Decimal

from django.db import migrations


SAMPLE_ORDERS = [
    ("Arun", "Masala Dosa", 2, Decimal("40.00")),
    ("Priya", "Idli", 4, Decimal("12.00")),
    ("Rahul", "Chicken Biryani", 1, Decimal("180.00")),
    ("Meena", "South Indian Meals", 1, Decimal("120.00")),
    ("Kavya", "Poori", 3, Decimal("25.00")),
]


def seed_orders(apps, schema_editor):
    FoodOrder = apps.get_model("foodapp", "FoodOrder")
    orders = FoodOrder.objects.using(schema_editor.connection.alias)
    if orders.exists():
        return

    orders.bulk_create(
        [
            FoodOrder(
                customer_name=customer,
                food_name=food,
                quantity=quantity,
                price=price,
            )
            for customer, food, quantity, price in SAMPLE_ORDERS
        ]
    )


class Migration(migrations.Migration):
    dependencies = [("foodapp", "0001_initial")]

    operations = [migrations.RunPython(seed_orders, migrations.RunPython.noop)]
