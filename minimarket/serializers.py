from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Product, Supplier


class UserSerializer(serializers.ModelSerializer):
    jumlah_produk = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'jumlah_produk']
        read_only_fields = ['id']

    def get_jumlah_produk(self, obj):
        return obj.products.count()


class CategorySerializer(serializers.ModelSerializer):
    jumlah_produk = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'nama_kategori', 'deskripsi', 'slug', 'tanggal_dibuat', 'jumlah_produk']
        read_only_fields = ['id', 'tanggal_dibuat']

    def get_jumlah_produk(self, obj):
        return obj.products.count()


class SupplierSerializer(serializers.ModelSerializer):
    jumlah_produk = serializers.SerializerMethodField()

    class Meta:
        model = Supplier
        fields = '__all__'

    def get_jumlah_produk(self, obj):
        return obj.products.count()


class ProductSerializer(serializers.ModelSerializer):
    penjual_detail = UserSerializer(source='penjual', read_only=True)
    kategori_detail = CategorySerializer(source='kategori', read_only=True)
    supplier_detail = SupplierSerializer(source='supplier', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'judul', 'deskripsi', 'harga', 'kondisi', 'status', 'stok',
            'tanggal_posting', 'tanggal_update',
            'penjual', 'penjual_detail',
            'kategori', 'kategori_detail',
            'supplier', 'supplier_detail'
        ]
        read_only_fields = ['id', 'tanggal_posting', 'tanggal_update']

    def validate_harga(self, value):
        if value <= 0:
            raise serializers.ValidationError("Harga harus lebih dari 0")
        return value

    def validate_stok(self, value):
        if value < 0:
            raise serializers.ValidationError("Stok tidak boleh negatif")
        return value
