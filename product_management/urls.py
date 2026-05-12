from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from products.views import ProductViewSet
from products import ui_views

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

schema_view = get_schema_view(
    openapi.Info(
        title="Product Management API",
        default_version='v1',
        description="A RESTful API for managing products. Supports full CRUD operations.",
        contact=openapi.Contact(email="admin@productmanager.dev"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # API endpoints
    path('api/', include(router.urls)),

    # Swagger / Redoc docs
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
    path('api/schema.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),

    # UI
    path('', ui_views.product_list_ui, name='product-list-ui'),
    path('products/add/', ui_views.product_add_ui, name='product-add-ui'),
    path('products/<int:pk>/edit/', ui_views.product_edit_ui, name='product-edit-ui'),
    path('products/<int:pk>/delete/', ui_views.product_delete_ui, name='product-delete-ui'),
]
