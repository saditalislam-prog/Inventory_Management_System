from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from inventory.views import (
    CategoryViewSet,
    CustomerViewSet,
    ProductViewSet,
    InvoiceViewSet,
    MyProfileView,
    InvoiceSummaryView,
)

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("customers", CustomerViewSet, basename="customer")
router.register("products", ProductViewSet, basename="product")
router.register("invoices", InvoiceViewSet, basename="invoice")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/profile/", MyProfileView.as_view(), name="profile"),
    path("api/reports/invoice-summary/", InvoiceSummaryView.as_view(), name="invoice-summary"),
    path("api-auth/", include("rest_framework.urls")),
]
