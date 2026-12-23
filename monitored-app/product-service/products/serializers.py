from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """Serializer for creating and retrieving products."""

    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'price', 'stock', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class StockAdjustmentSerializer(serializers.Serializer):
    """Validates stock reservation and release requests."""

    quantity = serializers.IntegerField(min_value=1)
