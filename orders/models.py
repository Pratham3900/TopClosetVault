from django.conf import settings
from django.db import models

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="orders")
    item = models.ForeignKey("catalog.Item", on_delete=models.PROTECT, related_name="orders")
    status = models.CharField(max_length=20, default="pending")
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_orders"

class Inspection(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="inspections")
    inspector = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    passed = models.BooleanField(null=True, blank=True)
    notes = models.TextField(blank=True)
    inspected_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_inspections"