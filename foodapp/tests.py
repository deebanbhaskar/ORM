from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import FoodOrder


class FoodOrderModelTests(TestCase):
    def test_total_price_uses_decimal_arithmetic(self):
        order = FoodOrder(
            customer_name="Arun",
            food_name="Dosa",
            quantity=3,
            price=Decimal("12.35"),
        )

        self.assertEqual(order.total_price, Decimal("37.05"))


class FoodOrderAdminTests(TestCase):
    def setUp(self):
        self.admin_user = get_user_model().objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="test-password",
        )
        self.client.force_login(self.admin_user)

    def test_homepage_redirects_to_django_admin(self):
        response = self.client.get(reverse("home"))

        self.assertRedirects(response, "/admin/")

    def test_food_orders_are_managed_in_django_admin(self):
        FoodOrder.objects.create(
            customer_name="Priya",
            food_name="Idli",
            quantity=2,
            price=Decimal("15.00"),
        )

        response = self.client.get(
            reverse("admin:foodapp_foodorder_changelist")
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Priya")
        self.assertContains(response, "30.00")
