import logging
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer, StockAdjustmentSerializer

logger = logging.getLogger(__name__)


@api_view(['GET'])
def health_check(request):
    """Return service health status."""
    return Response({'service': 'product-service', 'status': 'ok'})


class ProductListCreateView(generics.ListCreateAPIView):
    """List all products or create a new product."""

    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductDetailView(generics.RetrieveUpdateAPIView):
    """Retrieve or update a single product."""

    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@api_view(['POST'])
def reserve_stock(request, pk: int):
    """Atomically reserve product inventory if sufficient stock is available."""
    serializer = StockAdjustmentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    quantity = serializer.validated_data['quantity']

    with transaction.atomic():
        product = get_object_or_404(Product.objects.select_for_update(), pk=pk)
        if product.stock < quantity:
            logger.warning(
                'Insufficient stock for product_id=%s (requested=%s, available=%s)',
                pk,
                quantity,
                product.stock,
            )
            return Response(
                {
                    'detail': 'Insufficient stock',
                    'product_id': product.id,
                    'available': product.stock,
                },
                status=status.HTTP_409_CONFLICT,
            )

        product.stock -= quantity
        product.save(update_fields=['stock', 'updated_at'])

    logger.info('Reserved %s units of product_id=%s (remaining=%s)', quantity, pk, product.stock)
    return Response(ProductSerializer(product).data, status=status.HTTP_200_OK)


@api_view(['POST'])
def release_stock(request, pk: int):
    """Restore previously reserved inventory (e.g., when payment fails)."""
    serializer = StockAdjustmentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    quantity = serializer.validated_data['quantity']

    with transaction.atomic():
        product = get_object_or_404(Product.objects.select_for_update(), pk=pk)
        product.stock += quantity
        product.save(update_fields=['stock', 'updated_at'])

    logger.info('Released %s units back to product_id=%s (stock=%s)', quantity, pk, product.stock)
    return Response(ProductSerializer(product).data, status=status.HTTP_200_OK)
