from django.db import models

class Designer(models.Model):
    name = models.CharField(max_length=120, unique=True)
    country = models.CharField(max_length=80, blank=True)

    class Meta:
        db_table = "web_designers"

    def __str__(self):
        return self.name

class Item(models.Model):
    designer = models.ForeignKey(Designer, on_delete=models.PROTECT, related_name="items")
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_items"

    def __str__(self):
        return self.title