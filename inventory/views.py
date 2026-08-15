from decimal import Decimal
from django.db.models import DecimalField, ExpressionWrapper, F, Sum
from django.db.models.functions import Coalesce
from rest_framework import viewsets
from rest_framework.generics import RetrieveUpdateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category, Customer, Invoice, Product
from .permissions import IsManagerOrReadOnly
from .serializers import (
    CategorySerializer,
    CustomerSerializer,
    InvoiceSerializer,
    ProductSerializer,
    ProfileSerializer,
)

class MyProfileView(RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user.profile

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer
    permission_classes = [IsManagerOrReadOnly]

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("customer", "product").all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsManagerOrReadOnly]

class InvoiceSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        line_total = ExpressionWrapper(
            F("quantity") * F("price"),
            output_field=DecimalField(max_digits=16, decimal_places=2),
        )
        summary = Invoice.objects.aggregate(
            total_sales=Coalesce(
                Sum(line_total),
                Decimal("0.00"),
                output_field=DecimalField(max_digits=16, decimal_places=2),
            ),
            total_products_sold=Coalesce(Sum("quantity"), 0),
        )

        return Response({
            "total_invoices": Invoice.objects.count(),
            "total_sales": summary["total_sales"],
            "total_products_sold": summary["total_products_sold"],
        })
