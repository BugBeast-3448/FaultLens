import uuid
from django.db import models


class Payment(models.Model):
    """Represents a simulated payment transaction."""

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        SUCCESS = 'SUCCESS', 'Success'
        FAILED = 'FAILED', 'Failed'

    order_id = models.PositiveIntegerField(db_index=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    transaction_ref = models.CharField(max_length=64, unique=True, default=uuid.uuid4)
    error_message = models.CharField(max_length=255, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'Payment({self.transaction_ref}, order={self.order_id}, status={self.status})'
