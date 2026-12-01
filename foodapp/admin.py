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
