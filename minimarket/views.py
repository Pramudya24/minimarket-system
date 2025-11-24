from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Category, Product, Supplier
from .serializers import UserSerializer, CategorySerializer, ProductSerializer, SupplierSerializer


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk CRUD User
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        """
        Custom endpoint: GET /api/users/{id}/products/
        Nampilin semua produk dari user ini
        """
        user = self.get_object()
        products = user.products.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk CRUD Category
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        """
        Custom endpoint: GET /api/categories/{id}/products/
        Nampilin semua produk di kategori ini
        """
        category = self.get_object()
        products = category.products.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet untuk CRUD Product
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['judul', 'deskripsi']  # Search by judul atau deskripsi
    ordering_fields = ['harga', 'tanggal_posting']  # Bisa sort by ini
    
    def get_queryset(self):
        """
        Custom queryset: bisa filter by status, kategori, penjual
        Contoh: /api/products/?status=AVAILABLE&kategori=1
        """
        queryset = Product.objects.all()
        
        # Filter by status
        status = self.request.query_params.get('status', None)
        if status:
            queryset = queryset.filter(status=status)
        
        # Filter by kategori
        kategori_id = self.request.query_params.get('kategori', None)
        if kategori_id:
            queryset = queryset.filter(kategori_id=kategori_id)
        
        # Filter by penjual
        penjual_id = self.request.query_params.get('penjual', None)
        if penjual_id:
            queryset = queryset.filter(penjual_id=penjual_id)

        supplier_id = self.request.query_params.get('supplier')
        if supplier_id:
            queryset = queryset.filter(supplier_id=supplier_id)
        
        return queryset
    
class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        supplier = self.get_object()
        products = supplier.products.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)