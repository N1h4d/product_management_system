from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing products.

    list: Retrieve all products.
    create: Create a new product.
    retrieve: Retrieve a single product by ID.
    update: Fully update an existing product.
    partial_update: Partially update an existing product.
    destroy: Delete a product.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    @swagger_auto_schema(
        operation_summary="List all products",
        operation_description="Returns a list of all products in the database.",
        responses={200: ProductSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Create a product",
        operation_description="Creates a new product with the provided data.",
        request_body=ProductSerializer,
        responses={201: ProductSerializer, 400: "Validation error"},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Retrieve a product",
        operation_description="Returns details of a single product by its ID.",
        responses={200: ProductSerializer, 404: "Not found"},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Update a product",
        operation_description="Fully updates an existing product.",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Partially update a product",
        operation_description="Partially updates an existing product (only provided fields are updated).",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: "Validation error", 404: "Not found"},
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Delete a product",
        operation_description="Deletes a product by its ID.",
        responses={204: "No content", 404: "Not found"},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
