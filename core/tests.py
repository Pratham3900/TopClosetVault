from django.apps import apps
from django.test import TestCase
from django.urls import reverse


class SetupTests(TestCase):
    def test_home_page(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/home.html")

    def test_apps_registered(self):
        for name in ["core", "accounts", "catalog", "cart", "orders",
                     "consignments", "authenticity", "valuation", "shipping"]:
            self.assertTrue(apps.is_installed(name), name)