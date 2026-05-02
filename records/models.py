from django.db import models
from django.conf import settings

# Create your models here.

class Record(models.Model):
    TYPE_CHOICES = (
        ('income', 'Income'),
        ('expense', 'Expense'),
    )

    amount = models.DecimalField(max_digits = 10, decimal_places = 2)
    type = models.CharField(max_length = 10, choices = TYPE_CHOICES)
    category = models.CharField(max_length = 100)
    date = models.DateField()
    notes = models.TextField(blank = True)

    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    is_deleted = models.BooleanField(default = False)

    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.type} - {self.amount}"
        


